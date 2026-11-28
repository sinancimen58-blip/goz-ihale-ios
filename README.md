# Gözİhale

Ophthalmology procurement notice intelligence: source discovery, filtering, deduplication, persistence, API and iOS prototype.

## Current sprint

- 72-hour MVP execution target; milestones are verified, not assumed.
- **Live VPS collection verified (28 Nov 2026):** KHGM Central Purchasing, DMO and Pamukkale University Hospital HTML listings.
- SQLite ingestion, deduplication, source observation/provenance and scan ledger are active on the VPS.
- API exposes `/api/priority-notices`, `/api/health`, `/api/scan-summary`, `/api/scan-runs`, `/api/source-observations` and related collection endpoints.
- iOS prototype reads `/api/priority-notices` from an HTTPS-only configurable API URL; external HTTPS/iOS validation remains pending.
- VPS SSH deployment, Docker rebuild and local API/storage health checks were verified in GitHub Actions on 28 Nov 2026.
- VPS weekday scan schedule (09:00 and 17:00 Europe/Istanbul) was installed. The five-minute collection workflow was also verified over SSH using existing production deploy secrets.

## Live collection evidence (28 Nov 2026)

The deployed collector scanned the three official listing pages and recorded three successful source runs in its SQLite scan ledger:

| Official source | Links fetched | Relevant notices | New records |
|---|---:|---:|---:|
| KHGM Central Purchasing | 187 | 1 | 0 (already stored) |
| DMO | 86 | 0 | 0 |
| Pamukkale University Hospital | 151 | 0 | 0 |

The production API returned `status=ok` with primary, ingestion and scan-ledger storage checks all healthy. One relevant KHGM notice was already present; this run did not add a new notice. EKAP and Dokuz Eylül remain skipped after probe failures. Telegram was configured on the VPS; the outbox reported 0 pending, 0 failed and 1 previously sent item at verification time.

**Limitations:** A public HTTPS endpoint and iOS integration are still being verified. Source filtering can miss notices; official attachments and deadlines require human review.

## Start here

- [72-hour MVP runbook](docs/MVP_72H_RUNBOOK.md)
- [Collection setup](backend/COLLECTION_SETUP.md)
- [Docker setup](backend/DOCKER_SETUP.md)
- [Security checklist](backend/VPS_SECURITY_CHECKLIST.md)
- [iOS bootstrap](ios/BUILD_BOOTSTRAP.md)

## Local backend

See `backend/README.md` and `backend/DOCKER_SETUP.md`. Configure source keys and source adapters explicitly. Never commit tokens. The API write endpoints require a server-side token.

## Live source verification

The official source smoke workflow fetches, screens and persists results in an isolated CI SQLite database. CI source probes do not prove production deployment or continuous collection. See [workflow](.github/workflows/official-source-smoke.yml).

## Collection schedule

A VPS weekday 09:00/17:00 schedule was installed and exercised during deployment. The five-minute GitHub workflow uses the existing production SSH deployment secrets and runs `backend/scripts/run_live_scan.py` on the VPS, so it does not require separate `GOZ_IHALE_API_URL` or API-token secrets.

## Latest reliability improvement (2026-11-27)

- Source collection now retries transient DNS lookup failures in addition to transient HTTP/transport errors.
- Retry behavior is covered by automated tests; a retry succeeding is not itself proof that an official source has returned relevant notices.
