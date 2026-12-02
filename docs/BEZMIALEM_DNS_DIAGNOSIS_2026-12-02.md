# Bezmialem DNS failure — confirmed secondary-link cause (2026-12-02)

## Evidence

Source smoke #214 ran from the GitHub CI runner with no proxy environment variables:

- `bezmialem.edu.tr`: DNS `84.51.3.104` succeeded in 3/3 lookups.
- Root-page HTTP: 200 in both environment and direct urllib modes.
- TLS 1.2: succeeded; TLS 1.3: handshake failure.
- The actual `bezmialem_ihale` collector still failed with `gaierror errno=-2`.

Fourteen same-domain navigation subdomains were checked. Twelve resolved consistently; two failed all three lookups:

- `arsiv.bezmialem.edu.tr`
- `tahsilat.bezmialem.edu.tr`

The official page contains links to these subdomains. The adapter's domain rule allows any subdomain of the registered source domain, then validates each link by DNS. Its old link loop caught `ValueError` only, so `socket.gaierror` from a secondary navigation link aborted the complete collection even though the configured root listing was reachable.

## Fix

The generic official HTML adapter now:

- Keeps the configured root URL validation fatal and unchanged.
- Catches DNS `socket.gaierror` only while validating secondary links.
- Skips only the affected secondary link.
- Caches failed host/port pairs for the current scan to avoid repeated DNS retries.
- Logs the skipped hostname and errno, without logging a full URL.
- Keeps HTTPS-only, registered-domain, public-IP, redirect and certificate protections intact.

This does not resolve EKAP. EKAP DNS succeeds, but TLS handshakes fail for default, TLS 1.2 and TLS 1.3 in both environment and direct urllib modes. That remains a separate TLS endpoint/client compatibility investigation.

## Scope

No source registry, adapter allowlist, runtime configuration or production notice data is changed by this fix. The change is generic link-validation resilience, not a new source adapter.
