# Gözİhale — production deployment and source coverage evidence

**Evidence reviewed:** 2026-12-02 12:20 Europe/Istanbul  
**Current main SHA:** `047b94e8a72b6950dbb87e9f52cfd03e05ec8e5e`  
**Latest production backend SHA:** `72424fa31e1470e0cdfb5320e983a110fdadde4e`

## Main, PR and CI

- Main backend code is at `72424fa`, which merges PR #90 and skips DNS-failed secondary links in official HTML sources without weakening TLS verification.
- PR #92 merged as main commit `047b94e`. It removes the five-minute live-collection workflow's redundant `push` trigger while retaining the `*/5 * * * *` schedule and `workflow_dispatch`. It changes workflow/docs only, so the production backend remains at `72424fa`; no backend redeploy was needed for this workflow-only merge.
- PR #91 remains open for Bilecik EAH and Sivas İSM official listing catalogue additions, plus an Etimesgut target-only record. Its changes are not merged or deployed.
- Main backend CI #690: **300 passed, 3 warnings**; Python/shell validation, Docker Compose validation and backend image build passed.
- Main official-source smoke #217: workflow completed successfully. Required source probes passed; optional EKAP TLS diagnostics still fail as detailed below.
- Main VPS deployment #214: completed successfully and verified the exact production backend SHA over the public HTTPS health endpoint.
- PR #91 backend CI #692: **331 passed, 3 warnings**; operational-script validation, Docker Compose validation and backend image build passed.
- PR #91 official-source smoke #219: completed successfully on the pre-merge branch head. After incorporating PR #92's main commit, final-head checks must be rerun before PR #91 is merged.
- PR #92 backend CI #693 completed successfully. Its workflow-only change did not require an official-source smoke run.

Evidence:
- [Main workflow-ordering fix 047b94e](https://github.com/sinancimen58-blip/goz-ihale-ios/commit/047b94e8a72b6950dbb87e9f52cfd03e05ec8e5e)
- [PR #91](https://github.com/sinancimen58-blip/goz-ihale-ios/pull/91)
- [PR #92](https://github.com/sinancimen58-blip/goz-ihale-ios/pull/92)
- [Main backend CI #690](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46847216320)
- [Main official-source smoke #217](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46847216315)
- [VPS deployment #214](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46847216334)
- [PR #91 backend CI #692](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46849419739)
- [PR #91 official-source smoke #219](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46849419754)
- [PR #92 backend CI #693](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46849587154)

## Production deployment #214 — exact-SHA verified

Deployment #214 checked out and deployed:

`72424fa31e1470e0cdfb5320e983a110fdadde4e`

Verified in the deployment job:
- VPS SSH preparation succeeded.
- The remote deployment checked out the exact SHA above.
- The backend Docker image was built and the API container was running.
- The live-collection enablement script and HTTPS configuration step completed successfully.
- The script installed weekday 09:00 and 17:00 Europe/Istanbul source scans.
- Public HTTPS `/api/health` returned API status `ok`, the exact deployment SHA, and all three storage checks `ok`.
- Public HTTPS `/api/scan-summary` and the deployment's local scan-ledger output agreed on seven source runs.

Health evidence:
- `deployment_sha`: `72424fa31e1470e0cdfb5320e983a110fdadde4e`
- `primary_db`: `ok`
- `ingestion_db`: `ok`
- `scan_ledger_db`: `ok`
- `live_collection_configured`: `true`
- `sources_with_runs`: 7
- latest statuses at deployment: 7 success, 0 error.

## Latest production scheduled scan — run #171

Scheduled run #171 completed successfully on 2026-12-02 09:18 UTC (12:18 Europe/Istanbul) against the deployed backend SHA `72424fa`.

| Source | Fetched | Relevant | New | Updated | Status |
|---|---:|---:|---:|---:|---|
| KHGM Central | 190 | 1 | 0 | 0 | success |
| DMO | 103 | 0 | 0 | 0 | success |
| Pamukkale University | 151 | 0 | 0 | 0 | success |
| Turkish Red Crescent | 28 | 0 | 0 | 0 | success |
| Bezmialem | 117 | 0 | 0 | 0 | success |
| Yeni Yüzyıl University | 25 | 0 | 0 | 0 | success |
| Sivas Cumhuriyet CÜBAP | 95 | 0 | 0 | 0 | success |
| **Total** | **709** | **1** | **0** | **0** | **7/7 success** |

Telegram:
- configured: true
- outbox before dispatch: pending 0, sending 0, sent 1, failed 0
- dispatch: sent 0, failed 0, pending 0.

The one relevant KHGM record was already stored. The scheduled run created no new notice or update.

Evidence:
- [Scheduled five-minute live collection #171](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46849622908)

## Pre-deployment live-collection race and fix

Five-minute live-collection run #170 failed while push-triggered deployment #214 was still running:
- #170 and #214 started at 09:03:45 UTC.
- #170 reached the VPS before deployment #214 completed and ran the previous container. It reported Bezmialem error (0 fetched), so run #170 failed.
- Deployment #214 then checked out the exact main SHA, rebuilt/restarted the service and ran collection again; its production ledger showed 7/7 success, including Bezmialem with 117 fetched.
- This was a workflow-ordering race: both the deploy workflow and five-minute workflow reacted to the same push without dependency ordering.

PR #92 merged as `047b94e` and removed only the five-minute workflow's `push` trigger. The five-minute schedule and manual dispatch remain enabled. Run #171 is a scheduled run on the already-deployed backend and confirms the collector's post-deployment success; it does not by itself prove a sustained sequence of five-minute runs after the workflow edit.

Evidence:
- [Five-minute live collection #170](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46847216540)
- [Deployment #214](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46847216334)
- [PR #92 merged](https://github.com/sinancimen58-blip/goz-ihale-ios/pull/92)

## Source KPIs — current main only

Source registry, official catalogue, configured allowlist, target inventory and production ledger are separate measures. Target institutions are not counted as sources.

| KPI | Main value |
|---|---:|
| Registry records (source definitions) | 116 |
| Official source-catalogue entries | 81 |
| Aggregator catalogue entries | 2 |
| Public-access verified registry sources | 62 |
| Adapters implemented | 7 |
| Runtime configured sources | 7 |
| Latest production scan | 7/7 success |
| Latest production source failures | 0 |
| Gazi capture recall | 0/8 |
| Gazi end-to-end recall | 0/8 |
| Gazi false negatives | 8 |
| Gazi precision | Not measurable |
| Dedup benchmark | Not measured |

Target inventory (separate):
- 97 institutions
- 61 source-catalogued
- 36 target-only.

The Gazi benchmark contains eight independently reviewed historical Gazi notices. It is a source-specific coverage-gap sample, not a nationwide recall estimate. Precision cannot be measured in this sample, and no dedup ratio is reported because an independently reviewed duplicate/non-duplicate ground-truth set has not been built.

## Bezmialem and EKAP diagnostics

### Bezmialem

Latest main smoke #217 and PR smoke #219:
- `bezmialem.edu.tr` DNS resolves to `84.51.3.104`.
- Root page returns HTTP 200; default TLS and TLS 1.2 negotiate TLS 1.2 with cipher `ECDHE-RSA-AES256-SHA384`.
- TLS 1.3 handshake fails.
- Several secondary subdomains resolve successfully, but `arsiv.bezmialem.edu.tr` and `tahsilat.bezmialem.edu.tr` fail DNS with `gaierror errno=-2: Name or service not known`.
- Main commit #90 changed the official HTML adapter to skip secondary links after DNS failure. Production deployment #214 and scheduled run #171 then recorded Bezmialem success with 117 fetched records. TLS verification remains enabled.

This resolves the prior Bezmialem source-level production failure for the current collector path. The two unavailable secondary subdomains remain isolated failures; they are not treated as a failure of the primary source listing.

### EKAP

Latest main smoke #217 and PR smoke #219:
- DNS resolves `ekap.kik.gov.tr` to `94.55.123.183`.
- HTTP/TLS probes fail in both environment and direct modes with `SSLV3_ALERT_HANDSHAKE_FAILURE` under default TLS, TLS 1.2 and TLS 1.3.
- EKAP adapter remains inactive; no TLS verification weakening is proposed.

### Other optional source probes

- `khgm_supply`: `adapter_missing_or_invalid`.
- `deu_hospital_purchase`: `adapter_missing_or_invalid`.

Neither is among the seven runtime-configured production sources.

## Schedule and production access

- Deployment #214 provides actual SSH, remote checkout, Docker and public HTTPS health evidence.
- The VPS weekday 09:00/17:00 collection configuration is installed and was logged by deployment #214.
- Scheduled run #171 is a successful 7/7 post-deployment ledger sample. A sustained sequence of scheduled five-minute runs is still required before claiming stable cadence.
- PR #92 removed the push-triggered pre-deploy scan; future collector pushes no longer start a concurrent five-minute scan.
- Public health endpoint: `https://89.251.18.186/api/health`; deployment #214 verified it against the expected SHA.

## Next work

1. Re-run backend CI and official-source smoke on the final PR #91 head after incorporating main commit `047b94e`; merge only when those exact-head checks pass.
2. Merge PR #91 and require Deploy VPS to report the resulting exact SHA plus public HTTPS health before claiming the new main is deployed.
3. Verify several scheduled five-minute runs and the VPS weekday 09:00/17:00 ledger entries independently.
4. Test Bilecik and Sivas İSM pagination, attachment extraction and repeatable retrieval before adapter implementation.
5. Keep EKAP disabled until the TLS handshake behavior is understood on the same runner/VPS without weakening certificate verification.
6. Expand the Gazi independent ground-truth sample and create a separate dedup duplicate/non-duplicate benchmark.
7. Continue nationwide official endpoint discovery without counting target-only institutions as sources.
