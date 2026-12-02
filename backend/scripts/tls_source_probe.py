#!/usr/bin/env python3
"""Non-invasive DNS/TLS/HTTP diagnostics for blocked procurement sources.

The script is safe to run both in CI and inside the production API container.
It compares urllib's normal environment-proxy behavior with an explicit
direct-connect mode, while keeping certificate verification enabled.
"""
from __future__ import annotations

import ipaddress
import json
import os
import platform
import socket
import ssl
import sys
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

SOURCES = (
    (
        "ekap.kik.gov.tr",
        "https://ekap.kik.gov.tr/ekap/ilan/bultenindirme.aspx",
    ),
    (
        "bezmialem.edu.tr",
        "https://bezmialem.edu.tr/tr/Sayfalar/idari/satinalma-direktorlugu/ihaleler.aspx",
    ),
)
TLS_MODES = (
    ("default", None),
    ("TLS1.2", ssl.TLSVersion.TLSv1_2),
    ("TLS1.3", ssl.TLSVersion.TLSv1_3),
)
HTTP_MODES = ("environment", "direct")
BEZMIALEM_LINK_HOSTS = (
    "aday.bezmialem.edu.tr",
    "sanaltur.bezmialem.edu.tr",
    "ebys.bezmialem.edu.tr",
    "mail.bezmialem.edu.tr",
    "obs.bezmialem.edu.tr",
    "uzaktanegitim.bezmialem.edu.tr",
    "odeme.bezmialem.edu.tr",
    "avesis.bezmialem.edu.tr",
    "arsiv.bezmialem.edu.tr",
    "openaccess.bezmialem.edu.tr",
    "bilgiguvenligi.bezmialem.edu.tr",
    "tahsilat.bezmialem.edu.tr",
    "keyps.bezmialem.edu.tr",
    "kulturelmiras.bezmialem.edu.tr",
)
DNS_ATTEMPTS = 3
TIMEOUT_SECONDS = 5
PROXY_ENV_KEYS = (
    "HTTPS_PROXY", "https_proxy", "HTTP_PROXY", "http_proxy",
    "ALL_PROXY", "all_proxy", "NO_PROXY", "no_proxy",
)


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _safe_error(exc: BaseException) -> str:
    reason = getattr(exc, "reason", exc)
    errno = getattr(reason, "errno", getattr(exc, "errno", None))
    suffix = f" errno={errno}" if errno is not None else ""
    return f"{type(reason).__name__}{suffix}: {str(reason)[:160]}"


def resolve_host(host: str):
    """Repeat system DNS lookup and expose only public addresses."""
    attempts = []
    for _ in range(DNS_ATTEMPTS):
        try:
            infos = socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)
            public_addresses = set()
            non_public_count = 0
            for info in infos:
                address = info[4][0]
                try:
                    if ipaddress.ip_address(address).is_global:
                        public_addresses.add(address)
                    else:
                        non_public_count += 1
                except ValueError:
                    non_public_count += 1
            attempts.append({
                "status": "success" if public_addresses else "no_public_address",
                "addresses": sorted(public_addresses),
                "non_public_address_count": non_public_count,
            })
        except OSError as exc:
            attempts.append({"status": "error", "error": _safe_error(exc)})
    successful = next((item for item in attempts if item["status"] == "success"), None)
    return {
        "status": "success" if successful else "error",
        "addresses": successful["addresses"] if successful else [],
        "attempts": attempts,
    }


def probe_tls(host: str, address: str, mode: str, version):
    try:
        context = ssl.create_default_context()
        if version is not None:
            context.minimum_version = version
            context.maximum_version = version
        with socket.create_connection((address, 443), timeout=TIMEOUT_SECONDS) as raw:
            with context.wrap_socket(raw, server_hostname=host) as tls:
                cipher = tls.cipher()
                return {
                    "mode": mode,
                    "status": "success",
                    "negotiated_tls": tls.version(),
                    "cipher": cipher[0] if cipher else None,
                }
    except (ssl.SSLError, OSError, ValueError) as exc:
        return {"mode": mode, "status": "error", "error": _safe_error(exc)}


def probe_http(url: str, mode: str):
    """Probe the real urllib request path with or without environment proxies."""
    if mode not in HTTP_MODES:
        raise ValueError("HTTP probe mode must be 'environment' or 'direct'.")
    handlers = [_NoRedirect()]
    if mode == "direct":
        handlers.insert(0, ProxyHandler({}))
    opener = build_opener(*handlers)
    request = Request(
        url,
        headers={"User-Agent": "GozIhale/0.1 (connectivity diagnostic)"},
    )
    try:
        with opener.open(request, timeout=TIMEOUT_SECONDS) as response:
            sample = response.read(1024)
            return {
                "mode": mode,
                "status": "http_response",
                "http_status": getattr(response, "status", None),
                "bytes_read": len(sample),
            }
    except HTTPError as exc:
        # A 3xx/4xx/5xx response still proves DNS, TCP and TLS reached HTTP.
        return {
            "mode": mode,
            "status": "http_response",
            "http_status": exc.code,
            "bytes_read": 0,
        }
    except (URLError, OSError, TimeoutError, ssl.SSLError, ValueError) as exc:
        return {"mode": mode, "status": "error", "error": _safe_error(exc)}


def probe_host(host: str, url: str | None = None):
    dns = resolve_host(host)
    report = {"host": host, "dns": dns, "tls": [], "http": []}
    if dns["status"] == "success":
        for mode, version in TLS_MODES:
            attempts = [probe_tls(host, address, mode, version) for address in dns["addresses"]]
            success = next((item for item in attempts if item["status"] == "success"), None)
            report["tls"].append(success or attempts[0])
    else:
        report["tls"] = []
    target_url = url or f"https://{host}/"
    report["http"] = [probe_http(target_url, mode) for mode in HTTP_MODES]
    return report


def probe_bezmialem_link_hosts():
    """Check public DNS for subdomains linked from the official page navigation."""
    return [{"host": host, "dns": resolve_host(host)} for host in BEZMIALEM_LINK_HOSTS]


def main():
    proxy_keys = [name for name in PROXY_ENV_KEYS if os.environ.get(name)]
    print(
        f"Runtime: Python={sys.version.split()[0]} OpenSSL={ssl.OPENSSL_VERSION} "
        f"OS={platform.platform()} proxy_env_keys={proxy_keys}"
    )
    for host, url in SOURCES:
        print(json.dumps(probe_host(host, url), sort_keys=True))
    print(json.dumps({"group": "bezmialem_link_subdomains", "probes": probe_bezmialem_link_hosts()}, sort_keys=True))


if __name__ == "__main__":
    main()
