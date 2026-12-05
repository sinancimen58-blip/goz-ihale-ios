# GozIhale live source configuration

Collection is opt-in: a source must be listed in `GOZ_IHALE_ENABLED_SOURCE_KEYS` and have an explicitly configured adapter. Do not enable an unreviewed source. The adapters reject non-HTTPS, credentials, fragments, non-public IP addresses and redirects, and cap downloaded content. These checks are defense-in-depth, not a substitute for server isolation and connection-time IP pinning.

## Fast-start: official KHGM, DMO, Pamukkale and Kızılay HTML listings

The four reviewed public listing pages are:

- KHGM Central Purchasing: `https://khgm.saglik.gov.tr/TR-119527/ihale-duyurulari.html`
- DMO: `https://www.dmo.gov.tr/Ihale/Liste?type=1`
- Pamukkale University Hospital: `https://www.pau.edu.tr/ihale/tr`
- Türk Kızılay: `https://www.kizilay.org.tr/IhaleIlanlari`

For a VPS, run from the backend folder:

```bash
bash scripts/enable_live_collection.sh
```

The helper writes the four source allowlist values and the exact listing URLs to `.env`, generates a write token if none exists, rebuilds the API, runs all four scans, and reports the scan ledger. It preserves other .env entries. The API stays bound to loopback. When root and an active cron service are available, it installs a separate weekday 09:00/17:00 Europe/Istanbul schedule. It does not automatically skip Turkish public holidays.

## RSS/Atom sources

Configure the following only when the official portal offers a verified public feed:
- `GOZ_IHALE_ENABLED_SOURCE_KEYS`: comma-separated enabled keys
- `GOZ_IHALE_FEED_<SOURCE_KEY>`: verified public HTTPS feed URL

## API and security

- Set a strong server-side `GOZ_IHALE_API_WRITE_TOKEN`; never commit it.
- Configure HTTPS and restrict CORS to trusted clients.
- Persist the SQLite files via the Docker volume or equivalent.
- Keep the API private behind a TLS reverse proxy; do not expose the write API over plaintext HTTP.
- GitHub Actions five-minute collection uses `GOZ_IHALE_API_URL` and `GOZ_IHALE_API_TOKEN` secrets and sends the token only to HTTPS. The workflow fails visibly if either secret is missing, if HTTPS API/SQLite health is not verified, or if KHGM, DMO or Pamukkale is not enabled and adapter-ready. It verifies each scan response before reporting it.

## Run and verify

Inspect `/api/health`, `/api/sources`, `/api/scan-summary`, `/api/collected-notices`, and `/api/priority-notices`. Verify source links and deadlines; HTML list extraction does not replace manual review of official documents and attachments.

## Live VPS verification (28 Nov 2026)

The deployment workflow completed its SSH deployment and post-deploy checks on the VPS:

- API container was rebuilt and restarted.
- `/api/health` returned `status=ok`; primary, ingestion and scan-ledger SQLite checks all returned `ok`.
- Three source runs were recorded as successful.
- KHGM Central: 187 links fetched, 1 relevant record, 0 new (1 unchanged).
- DMO: 86 links fetched, 0 relevant.
- Pamukkale: 151 links fetched, 0 relevant.
- Priority-notices endpoint returned 1 persisted record.
- Telegram was configured; at verification time the outbox had 0 pending, 0 failed and 1 sent record.
- VPS weekday 09:00 and 17:00 Europe/Istanbul scans were installed.

The deployment verification was performed from the VPS against its loopback API. It does **not** independently verify a public HTTPS endpoint or the GitHub five-minute workflow.

## Current probe status (28 Nov 2026)

The latest completed probe at [GitHub Actions run 46112337925](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46112337925) used temporary databases; it is not production proof:

- KHGM central: 187 links fetched, 1 relevant.
- Pamukkale University Hospital: 151 links fetched, 0 relevant.
- DMO: 86 links fetched, 0 relevant.
- EKAP: probe failed; keep disabled.
- Dokuz Eylül: network probe failed; keep disabled.
- KHGM Supply: adapter/configuration missing or invalid; keep disabled.
- Kızılay: isolated HTML smoke test fetched 28 links; production scan verification follows activation.

## Optional Telegram alert delivery

Set `GOZ_IHALE_TELEGRAM_BOT_TOKEN` and `GOZ_IHALE_TELEGRAM_CHAT_ID` only in the server's secret environment. The collector stores new/important alert candidates in a deduplicated outbox and delivers them on collection runs when configured. Pending messages are retained without credentials. Status is available at `GET /api/notification-status`; authenticated retry is `POST /api/dispatch-alerts`. Failed deliveries stop after eight attempts.

## Phase 1 hospital listings

After the live source smoke passes, append `gazi_ihsis_procurement`,
`yuregir_hospital_purchase` and `dr_ersin_arslan_eah_purchase` to both `GOZ_IHALE_ENABLED_SOURCE_KEYS` and
`GOZ_IHALE_HTML_SOURCE_KEYS` in the VPS environment and recreate the backend
container. The adapters use the registered listing URLs. The deployment helper preserves these explicit opt-ins. All three listings include
historical notices, and the first production scan may queue alerts for previously
unseen entries. Gazi supplies a portal-local reference and offer date. Yüreğir and Dr. Ersin Arslan
supply official document links and may omit publication and offer dates.

VPS scans invoked through `scripts/run_live_scan.py` share a lock. CÜBAP and
EKAP errors remain visible in the scan ledger and Actions warnings. Failures from
the other enabled sources still fail the scheduled scan.

- CÜBAP backlog: confirm the official public endpoint and investigate current HTTP errors.
- EKAP backlog: investigate the TLS handshake with certificate verification enabled.
- Bezmialem work follows verification of the hospital adapters and the scheduled scan.
