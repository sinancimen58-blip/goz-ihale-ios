# Docker backend setup (development and self-hosting)

Requirements: Docker and Docker Compose.

## Local development

1. Copy `.env.example` to `.env`, set a strong write token and reviewed source configuration, then restrict it (`chmod 600 .env`). Never commit `.env`.
2. From this directory, run `docker compose up --build -d`.
3. Open `http://localhost:8000/` for a local API status or `http://localhost:8000/docs` for development Swagger.
4. The primary database, ingestion database and scan ledger are stored under `/data` in the persistent named volume `gozihale_data`.
5. Run tests from the repository root: `pytest -q backend/tests`.

## Source configuration

Enable only reviewed source keys and adapter URLs. The current VPS activation helper configures six reviewed official HTML listings: KHGM central notices, DMO, Pamukkale University Hospital, Türk Kızılay, Bezmialem and İstanbul Yeni Yüzyıl. Post-deploy verification must check both newly added sources separately; catalog-only targets must not be counted as active scans.

## Production deployment

A VPS deployment exists and is managed by `.github/workflows/deploy-vps.yml` using protected SSH secrets. For production, keep `backend/.env` on the host, use the loopback-only Compose binding behind Nginx, TLS, a protected write token, backups and hardened access controls. The shared write token is not a substitute for user authentication/authorization. Production health, scan ledger and public HTTPS verification are checked by the deployment workflow.
