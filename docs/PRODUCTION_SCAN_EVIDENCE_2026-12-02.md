# Gözİhale — production deployment and collection evidence (2026-12-02, final)

**Evidence reviewed:** 2026-12-02 06:18 Europe/Istanbul  
**Current main SHA:** `ddd1358e9ba22d30609ebd70f2f880d26e42bebc`  
**Production deployment SHA:** `ddd1358e9ba22d30609ebd70f2f880d26e42bebc`

## Main, PR and CI

- PR #72 (source-discovery triage) merged.
- PR #73 (deployment/production evidence) merged.
- PR #74 (Dr. Ekrem Tok catalogue reconciliation) merged.
- No open PRs remained after PR #74 merged.
- Main backend CI #651 passed: **308 tests passed, 3 warnings**; operational-script validation, Docker Compose validation and backend image build all passed.
- PR #74's first backend attempt failed during collection because the newly inserted catalogue line contained a literal escaped newline. This was corrected in head commit `8b18f7f37223b2a17e7497c9c1a285a3c80173f8`; final backend run #650 passed with 308 tests and 3 warnings, and source smoke #188 passed.

Links:
- PR #72: https://github.com/sinancimen58-blip/goz-ihale-ios/pull/72
- PR #73: https://github.com/sinancimen58-blip/goz-ihale-ios/pull/73
- PR #74: https://github.com/sinancimen58-blip/goz-ihale-ios/pull/74
- Main commit: https://github.com/sinancimen58-blip/goz-ihale-ios/commit/ddd1358e9ba22d30609ebd70f2f880d26e42bebc
- Main CI #651: https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46801269784
- PR #74 backend CI #650: https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46800977048
- PR #74 source smoke #188: https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46800977077

## Exact-SHA deployment — run #202

Deployment run #202 completed successfully and deployed the exact current main SHA `ddd1358e9ba22d30609ebd70f2f880d26e42bebc`.

The workflow:
- passed its test job, including backend tests, script validation, Docker Compose validation and backend image build;
- passed production SSH secret validation and SSH preparation;
- ran the remote deployment/collection/audit sequence;
- passed the public HTTPS health verification against the expected SHA.

The public health response confirmed:
- `status=ok`
- `deployment_sha=ddd1358e9ba22d30609ebd70f2f880d26e42bebc`
- `primary_db=ok`
- `ingestion_db=ok`
- `scan_ledger_db=ok`
- `live_collection_configured=true`
- `sources_with_runs=7`
- latest source status counts: 6 success, 1 error

**Important:** The deployment workflow's remote live-collection step returned non-zero because Bezmialem failed. The workflow is configured to continue to the exact-SHA public health check; that health check passed. Thus deployment and API/storage health are verified, but all-source collection health is not.

Run: https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46801269889

## Latest production scan ledger — deployment run #202

The deployment's live-collection/audit log contains seven source results:

| Source | Status | Fetched | Relevant | New | Updated | Unchanged |
|---|---|---:|---:|---:|---:|---:|
| KHGM central notices | success | 190 | 1 | 0 | 0 | 1 |
| DMO | success | 96 | 0 | 0 | 0 | 0 |
| Pamukkale University Hospital | success | 151 | 0 | 0 | 0 | 0 |
| Türk Kızılay | success | 28 | 0 | 0 | 0 | 0 |
| Bezmialem | error | 0 | 0 | 0 | 0 | 0 |
| İstanbul Yeni Yüzyıl University e-tender | success | 25 | 0 | 0 | 0 | 0 |
| Sivas Cumhuriyet CÜBAP | success | 95 | 0 | 0 | 0 | 0 |

Totals:
- **6 successful sources / 7**
- **585 fetched items**
- 1 relevant KHGM notice, already present and unchanged
- 0 new notices and 0 updated notices
- Telegram outbox: pending 0, failed 0; no new Telegram message sent

The latest ledger timestamps are 2026-12-02 03:16:28–03:16:46 UTC (06:16:28–06:16:46 Türkiye time).

A separate push-triggered live-collection run #156 also reached the VPS over SSH, wrote seven source run records and returned 6 success / 1 error. It is a push event, not evidence that the five-minute cron fired:
https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46801269956

## Five-minute schedule cadence

The workflow file `.github/workflows/five-minute-collection.yml` declares `cron: "*/5 * * * *"`. However, the latest 100 Actions run records reviewed contain no scheduled run after scheduled run #155 at 2026-12-02 02:24:27 UTC. Run #156 was triggered by a push, not by the cron.

Therefore:
- VPS SSH and live scan-ledger access are verified by runs #156 and #202.
- The configured five-minute schedule is **not currently evidenced as firing** after #155.
- Whether the schedule is disabled, paused or delayed could not be established from the available workflow-run evidence.

## Source KPI snapshot

These dimensions are separate and must not be conflated.

| KPI | Evidence-backed value |
|---|---:|
| Source registry definitions | 111 |
| Public-access verified | 57 |
| Institutional/official source catalogue entries (`SOURCES`) | 71 |
| Aggregator catalogue entries (`AGGREGATORS`) | 2 |
| Adapter implementation (`official_html`) | 7 |
| Runtime-configured source keys | 7 |
| Latest production scan | 6/7 success; 1 error |
| Independent recall benchmark | Gazi only: 8 manually reviewed relevant notices; 0/8 capture, 0/8 end-to-end; 8 false negatives |
| Dedup benchmark | Not measured |

The Gazi sample is source-specific, not a nationwide recall estimate. Precision cannot be measured from this sample. No deduplication ratio is claimed.

Target inventory remains separate: **91 institutions**, 55 marked source-catalogued and 36 target-only. These institutions are not additional source definitions.

## Source catalogue reconciliation and duplicate checks

PR #74 added the existing `dr_ekrem_tok_purchase` source to the institutional/official `SOURCES` catalogue:
- The registry key already existed and remains unchanged.
- The matching `dr_ekrem_tok` target-inventory row already existed and remains unchanged.
- The catalogue was missing this existing key; the PR closes that reconciliation gap only.
- No new registry record, target row, adapter, enabled flag, runtime configuration or production scan was added.

The official listing was directly reviewed on 2026-12-02. It is dated 2026-12-01 and shows current dated medical/equipment and maintenance notices. It also lists a historical “Göz Acil Yıkama Kiti” notice with a 2026-01-26 deadline. The historical eye item is not presented as currently open:
https://ekremtokrsh.saglik.gov.tr/TR-402815/dogrudan-temin-ilanlari.html

Other official listing re-checks produced no new source keys:
- Yüreğir already exists in registry, catalogue and target inventory. Its current page lists ophthalmic drape/eye-pad, fako cassette, blepharoplasty set and eye-lens purchases: https://yuregirdh.saglik.gov.tr/TR-1580608/dogrudan-temin-ilanlar.html
- Konya Numune already exists in registry, catalogue and target inventory; no duplicate was added: https://konyanumunedh.saglik.gov.tr/TR-1516824/dogrudan-temin-ilanlari.html

## Failure diagnostics

### Bezmialem

Production deployment #202:
- Status: error
- Fetch: 0
- Retry count: 2
- Duration: 12,647 ms
- Error: `gaierror errno=-2 — Name or service not known`

The same main source-smoke run #189 resolved `bezmialem.edu.tr` to `84.51.3.104`. Default TLS and TLS 1.2 succeeded using TLS 1.2; TLS 1.3 returned a handshake failure. The CI resolver result does not establish that the VPS resolver is healthy. Root cause remains unconfirmed; inspect VPS resolver/upstream DNS before changing retry or source behavior.

### EKAP

Source smoke #189 resolved `ekap.kik.gov.tr` to `94.55.123.183`, but default TLS, TLS 1.2 and TLS 1.3 all returned `SSLV3_ALERT_HANDSHAKE_FAILURE`. EKAP is not in the seven-source production allowlist; no production scan success is claimed.

### Other source-smoke results

Main source-smoke run #189 passed because the required source probes succeeded. Optional probes reported:
- `khgm_supply`: `adapter_missing_or_invalid`
- `deu_hospital_purchase`: `adapter_missing_or_invalid`
- `ekap`: TLS handshake error
- `bezmialem_ihale`: DNS resolution error

The isolated CI SQLite database captured one KHGM “Göz Poliklinik Sistemi Alımı” notice as new in that fresh test database. This is not a new production notice; production ledger reports the existing KHGM notice unchanged.

Source smoke #189: https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46801269973

## Next actions

1. Diagnose Bezmialem VPS resolver/upstream DNS directly and compare it with the successful CI DNS/TLS 1.2 probe.
2. Continue EKAP TLS handshake analysis; keep EKAP out of runtime configuration until a stable request succeeds.
3. Investigate why the five-minute cron has not emitted a scheduled run after #155; do not treat push-triggered #156 as a schedule success.
4. Validate listing and attachment extraction before implementing adapters for catalog-only sources.
5. Expand independently reviewed recall ground truth beyond Gazi.
6. Build an adjudicated duplicate-pair dataset before reporting dedup quality.

This evidence does not establish nationwide recall, precision or deduplication quality.
