# Gözİhale — production collection evidence (2026-12-01)

**Evidence date:** 2026-12-01  
**Main SHA:** `6f54527e0c6d64a847c8547562bd5b3643ef7262`  
**Scope:** Phase 1 operational evidence only; not a nationwide coverage or recall claim.

## Deployment verification

- GitHub Actions deployment workflow run #195 completed successfully overall.
- Public HTTPS health verification returned `status=ok`, deployment SHA matching the expected main SHA above, and `primary_db`, `ingestion_db`, and `scan_ledger_db` checks all `ok`.
- `live_collection_configured=true`.
- The deployment workflow's live-collection step reported a source failure (Bezmialem); the subsequent exact-SHA HTTPS health verification passed. The health check therefore proves the deployed revision and service/storage health, not that every source is healthy.

Run: https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46694616875

## Production scan ledger evidence from the run

The production scan returned seven source runs: six successes and one error.

| Source | Status | Fetched | Relevant |
|---|---|---:|---:|
| KHGM central notices | success | 190 | 1 |
| DMO | success | 100 | 0 |
| Pamukkale University Hospital | success | 151 | 0 |
| Turkish Red Crescent (Kızılay) | success | 28 | 0 |
| Bezmialem | error | 0 | 0 |
| İstanbul Yeni Yüzyıl University e-tender | success | 25 | 0 |
| Sivas Cumhuriyet CÜBAP | success | 95 | 0 |

The KHGM relevant notice was already present and reported unchanged in this run. The scan found no new alert candidates; Telegram outbox had no pending or failed items and the dispatch returned zero newly sent messages.

The five-minute collection workflow run #145 also completed with a failure because Bezmialem was the failed source. This is a source-level failure, not a service-health or deployment-SHA failure.

Run: https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46718476974

## Seven KPI snapshot

| KPI | Evidence-backed status |
|---|---|
| Source registry | 108 source definitions in `backend/app/collector/registry.py` |
| Public-access verification | 57 verified in deployment audit |
| Adapter implementation | 7 |
| Configured allowlist | 7 |
| Production routine scan | 6/7 success in the observed run; 1 error |
| Independent recall benchmark | Gazi sample only: 0/8 capture, 0/8 end-to-end; 8 false negatives; not a nationwide estimate |
| Dedup benchmark | Not measured |

The deployment audit reported 101 catalog-only sources; do not count institution target inventory as source records.

## Failure diagnosis

- **Bezmialem:** production collection returned a DNS resolution error (`gaierror`, name/service not known) after retries. A public search crawler could retrieve the official page on the same date, so the observed production resolver error is not proof that the domain is permanently unavailable. Repeatable resolver/host diagnostics are required before changing the source URL or adapter.
- **EKAP:** the isolated official-source smoke probe reported TLS handshake failure; EKAP was not part of the seven-source production allowlist run.
- **KHGM supply and Dokuz Eylül:** the isolated smoke probe reported adapter missing/invalid; no production run is claimed for either.

## Limitations

This snapshot does not establish nationwide recall, precision, deduplication quality, or stable coverage of all public procurement sources. The Gazi benchmark remains source-specific, and deduplication has no independently reviewed benchmark.
