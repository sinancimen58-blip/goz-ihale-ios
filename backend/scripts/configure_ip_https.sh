#!/usr/bin/env bash
set -euo pipefail

# GozIhale HTTPS on the VPS public IPv4. IP certificates are short-lived,
# so unattended Certbot renewal is installed and verified.
IP="89.251.18.186"
CONF="/etc/nginx/conf.d/gozihale-https.conf"
CERT_DIR="/etc/letsencrypt/live/${IP}"
MARKER="# GozIhale IP HTTPS managed configuration"

if [ "$(id -u)" -ne 0 ]; then
  exec sudo -n bash "$0"
fi

command -v nginx >/dev/null 2>&1 || { echo "Nginx is required; HTTPS setup aborted." >&2; exit 1; }
systemctl is-active --quiet nginx || { echo "Nginx must be active before HTTPS setup." >&2; exit 1; }

# Certbot 5.3+ supports IP identifiers with the shortlived profile.
if ! command -v snap >/dev/null 2>&1; then
  apt-get update
  apt-get install -y snapd
fi
systemctl enable --now snapd.socket
if snap list certbot >/dev/null 2>&1; then
  snap refresh certbot
else
  snap install certbot --classic
fi
CERTBOT="/snap/bin/certbot"
if [ ! -x "$CERTBOT" ]; then
  echo "Certbot snap executable not found." >&2
  exit 1
fi
VERSION="$("$CERTBOT" --version | awk '{print $2}')"
if [ "$(printf '%s\n' 5.3.0 "$VERSION" | sort -V | head -n1)" != "5.3.0" ]; then
  echo "Certbot 5.3.0 or newer is required for IP certificates; found $VERSION." >&2
  exit 1
fi

# Obtain the first certificate with Nginx temporarily stopped so Certbot can
# bind port 80. Restore Nginx on failure as well.
if [ ! -s "$CERT_DIR/fullchain.pem" ] || [ ! -s "$CERT_DIR/privkey.pem" ]; then
  systemctl stop nginx
  restore_nginx() { systemctl start nginx || true; }
  trap restore_nginx EXIT
  "$CERTBOT" certonly --standalone --preferred-profile shortlived \
    --ip-address "$IP" --non-interactive --agree-tos \
    --register-unsafely-without-email
  systemctl start nginx
  trap - EXIT
fi

# Renewal hooks: only stop Nginx when Certbot is actually attempting renewal.
mkdir -p /etc/letsencrypt/renewal-hooks/pre /etc/letsencrypt/renewal-hooks/post /etc/letsencrypt/renewal-hooks/deploy
cat > /etc/letsencrypt/renewal-hooks/pre/01-gozihale-stop-nginx <<'HOOK'
#!/bin/sh
if systemctl is-active --quiet nginx; then
  systemctl stop nginx
fi
HOOK
cat > /etc/letsencrypt/renewal-hooks/post/99-gozihale-start-nginx <<'HOOK'
#!/bin/sh
systemctl start nginx
HOOK
cat > /etc/letsencrypt/renewal-hooks/deploy/99-gozihale-reload-nginx <<'HOOK'
#!/bin/sh
if systemctl is-active --quiet nginx; then
  systemctl reload nginx
else
  systemctl start nginx
fi
HOOK
chmod 755 /etc/letsencrypt/renewal-hooks/pre/01-gozihale-stop-nginx \
  /etc/letsencrypt/renewal-hooks/post/99-gozihale-start-nginx \
  /etc/letsencrypt/renewal-hooks/deploy/99-gozihale-reload-nginx

# Do not overwrite an unrelated Nginx file.
if [ -e "$CONF" ] && ! grep -Fq "$MARKER" "$CONF"; then
  echo "Existing Nginx config at $CONF is not managed by GozIhale; refusing to overwrite." >&2
  exit 1
fi
cat > "$CONF" <<NGINX
$MARKER
server {
    listen 443 ssl;
    server_name $IP;

    ssl_certificate $CERT_DIR/fullchain.pem;
    ssl_certificate_key $CERT_DIR/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_http_version 1.1;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto https;
        proxy_read_timeout 60s;
    }
}
NGINX
chmod 644 "$CONF"

nginx -t
if ! nginx -T 2>&1 | grep -Fq "$CONF"; then
  echo "Nginx does not include $CONF; HTTPS config is not active." >&2
  exit 1
fi
systemctl reload nginx

# Ensure the Certbot snap renewal timer is active and test renewal using staging.
systemctl enable --now snap.certbot.renew.timer
systemctl is-active --quiet snap.certbot.renew.timer
"$CERTBOT" renew --dry-run

# Verify the certificate and API locally through the TLS server block.
health="$(curl --fail --silent --show-error --max-time 30 \
  --resolve "$IP:443:127.0.0.1" "https://$IP/api/health")"
printf '%s' "$health" | python3 -c '
import json, sys
d=json.load(sys.stdin)
assert d.get("status") == "ok", "API health status is not ok"
checks=d.get("storage_checks", {})
assert checks.get("primary_db") == "ok"
assert checks.get("ingestion_db") == "ok"
assert checks.get("scan_ledger_db") == "ok"
'
echo "HTTPS health, SQLite storage, and Certbot renewal dry-run verified for $IP."
