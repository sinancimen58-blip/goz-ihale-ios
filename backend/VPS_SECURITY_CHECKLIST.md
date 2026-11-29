# VPS Deployment and Security Checklist

This checklist applies to the Gözİhale FastAPI prototype deployed on an Ubuntu VPS behind Nginx.

## Verified deployment baseline (29 November 2026)

- Production VPS deployment and public HTTPS health verification succeeded on commit `92319a2e93f4fa7ce29ac7d636c4423ecdbbe2e4` (workflow Deploy VPS #110). A newer main commit was in the deployment queue at the snapshot time.
- Health check returned `status=ok`; primary, ingestion and scan-ledger SQLite checks were `ok`; the deployment SHA was stamped and verified.
- Three production HTML sources are enabled: KHGM Central Purchasing, DMO and Pamukkale University Hospital. The deployment scan recorded 187, 86 and 151 fetched links respectively; one relevant KHGM candidate was unchanged.
- Telegram credentials were confirmed configured; the latest recorded outbox state was 0 pending, 0 failed and 1 previously sent item. A Telegram send does not prove user-read or iOS E2E.
- API port 8000 is bound to loopback behind Nginx; HTTPS and Certbot renewal dry-run were verified.
- The iOS simulator build has passed in CI. A real iPhone session, live iOS/API E2E, and production authentication remain unverified.
- The active source count is three. Catalog entries and target search plans do not count as live adapters or successful scans.

## Network and port binding

Compose should bind the API only to loopback:
`127.0.0.1:${GOZ_IHALE_PORT:-8000}:8000`.
Do not expose port 8000, SQLite files or the Docker socket publicly.

## Host firewall and Nginx

- Allow only required SSH, HTTP and HTTPS; restrict SSH if possible.
- Proxy Nginx to `http://127.0.0.1:8000`, preserve Host/forwarded headers and use a trusted certificate.
- TLS renewal is automated; verify the timer and renewal dry-run after changes.
- Restrict or disable Swagger/OpenAPI endpoints in production.
- Configure request-size, timeout and rate limits; audit public read endpoints and CORS policy.

## Secrets and access control

- Keep `backend/.env` outside Git, owner-controlled and mode 600. Never store tokens in iOS or source code.
- Write/collection endpoints use a shared server-side write-token gate. This is not a user identity or role system.
- Before production users, implement strong authentication, authorization and least privilege. The current demo-session UI is not real authentication.
- Rotate secrets if exposed and use a protected secret store.

## Database and backup

- Keep SQLite stores on the persistent Docker volume.
- Set up encrypted daily backups and an off-server copy; periodically test restore.
- Avoid copying SQLite while writes are active unless using a safe SQLite backup method.

## Automated deployment

The repository workflow `.github/workflows/deploy-vps.yml` uses production secrets for SSH and deploys on backend changes. Verify host-key pinning, deploy-user privileges, the path and the protected GitHub Environment. Do not commit the VPS `.env`.

## Validation after a change

1. Run backend tests and Docker Compose validation.
2. Check `docker compose ps` and local `/api/health`.
3. Verify `/api/scan-summary` and the scan ledger separately from storage health.
4. Verify Nginx configuration and public HTTPS health with the deployment SHA.
5. Confirm source runs, relevant/new counts and Telegram outbox state.
6. Test iOS against the deployed HTTPS API on a physical device.
7. Confirm firewall and port exposure.

## Notice integrity

Treat notice records as candidates until the official source, publication date, deadline, technical attachments and current tender status are checked. Do not present demo/sample records as real notices.
