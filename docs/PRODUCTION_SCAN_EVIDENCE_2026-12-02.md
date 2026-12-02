# Gözİhale — production deployment and source coverage evidence

**Evidence reviewed:** 2026-12-02 12:10 Europe/Istanbul  
**Main SHA:** `72424fa31e1470e0cdfb5320e983a110fdadde4e`  
**Latest production backend SHA:** `72424fa31e1470e0cdfb5320e983a110fdadde4e`

## Main, PR and CI

- Main includes PR #90, merged as `72424fa`; the fix skips DNS-failed secondary links in official HTML sources without disabling TLS verification.
- PR #91 is open for the Bilecik EAH and Sivas İSM official listing catalogue additions, plus an Etimesgut target-only record. It is not merged or deployed.
- Main backend CI #690: **300 passed, 3 warnings**; Python/shell validation, Docker Compose validation and backend image build passed.
- Main official-source smoke #217: workflow completed successfully. Required source probes passed; optional EKAP TLS diagnostics still fail as detailed below.
- Main VPS deployment #214: completed successfully and verified the exact main SHA over the public HTTPS health endpoint.
- PR #91 backend CI #691: **331 passed, 3 warnings**; operational-script validation, Docker Compose validation and backend image build passed.
- PR #91 official-source smoke #218: completed successfully. These PR checks do not mean the PR is deployed.

Evidence:
- [Main commit 72424fa](https://github.com/sinancimen58-blip/goz-ihale-ios/commit/72424fa31e1470e0cdfb5320e983a110fdadde4e)
- [PR #91](https://github.com/sinancimen58-blip/goz-ihale-ios/pull/91)
- [Main backend CI #690](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46847216320)
- [Main official-source smoke #217](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46847216315)
- [VPS deployment #214](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46847216334)
- [PR #91 backend CI #691](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46849046293)
- [PR #91 official-source smoke #218](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46849046288)

## Production deployment #214 — exact-SHA verified

Deployment #214 checked out and deployed:

`72424fa31e1470e0cdfb5320e983a110fdadde4e`

Verified in the deployment job:
- VPS SSH preparation succeeded.
- The remote deployment checked out the exact SHA above.
- The backend Docker image was built and the API container was running.
- The live-collection enablement script and HTTPS configuration step completed successfully.
- Public HTTPS `/api/health` returned API status `ok`, the exact deployment SHA, and all three storage checks `ok`.
- Public HTTPS `/api/scan-summary` and the deployment's local scan-ledger output agreed on seven source runs.

Health evidence:
- `deployment_sha`: `72424fa31e1470e0cdfb5320e983a110fdadde4e`
- `primary_db`: `ok`
- `ingestion_db`: `ok`
- `scan_ledger_db`: `ok`
- `live_collection_configured`: `true`
- `sources_with_runs`: 7
- latest statuses: 7 success, 0 error.

## Latest production scan ledger — deployment #214

| Source | Fetched | Relevant | New | Updated | Unchanged | Status |
|---|---:|---:|---:|---:|---:|---|
| KHGM Central | 190 | 1 | 0 | 0 | 1 | success |
| DMO | 101 | 0 | 0 | 0 | 0 | success |
| Pamukkale University | 151 | 0 | 0 | 0 | 0 | success |
| Turkish Red Crescent | 28 | 0 | 0 | 0 | 0 | success |
| Bezmialem | 117 | 0 | 0 | 0 | 0 | success |
| Yeni Yüzyıl University | 25 | 0 | 0 | 0 | 0 | success |
| Sivas Cumhuriyet CÜBAP | 95 | 0 | 0 | 0 | 0 | success |
| **Total** | **707** | **1** | **0** | **0** | **1** | **7/7 success** |

The one relevant KHGM record was already stored and unchanged. The production run created no new notice or update.

Telegram:
- configured: true
- outbox before dispatch: pending 0, sending 0, sent 1, failed 0
- dispatch: sent 0, failed 0, pending 0.

## Pre-deployment live-collection race

Five-minute live-collection run #170 failed while the push-triggered deployment #214 was still running:
- #170 started at 09:03:45 UTC and ran the then-existing VPS container before deployment #214 completed.
- It reported 6/7 success and Bezmialem error (0 fetched).
- Deployment #214 then checked out the exact main SHA, rebuilt/restarted the service and ran the live collection again; that later production ledger showed 7/7 success, including Bezmialem 117 fetched.
- This is evidence of a workflow-ordering race, not evidence that the post-deployment collector still fails. The five-minute workflow has both a `push` trigger and a schedule, while the deploy workflow also runs on `push`; they have no dependency ordering. A separate workflow change should remove the pre-deploy push scan or explicitly gate it after deployment.

Evidence:
- [Five-minute live collection #170](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46847216540)
- [Deployment #214](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46847216334)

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

Latest main smoke #217 and PR smoke #218:
- `bezmialem.edu.tr` DNS resolves to `84.51.3.104`.
- Root page returns HTTP 200; default TLS and TLS 1.2 negotiate TLS 1.2 with cipher `ECDHE-RSA-AES256-SHA384`.
- TLS 1.3 handshake fails.
- Several secondary subdomains resolve successfully, but `arsiv.bezmialem.edu.tr` and `tahsilat.bezmialem.edu.tr` fail DNS with `gaierror errno=-2: Name or service not known`.
- Main commit #90 changed the official HTML adapter to skip secondary links after DNS failure. The production ledger then recorded Bezmialem success with 117 fetched records. TLS verification remains enabled.

This resolves the prior Bezmialem source-level production failure for the current collector path. The two unavailable secondary subdomains remain isolated failures; they are not treated as a failure of the primary source listing.

### EKAP

Latest main smoke #217 and PR smoke #218:
- DNS resolves `ekap.kik.gov.tr` to `94.55.123.183`.
- HTTP/TLS probes fail in both environment and direct modes with `SSLV3_ALERT_HANDSHAKE_FAILURE` under default TLS, TLS 1.2 and TLS 1.3.
- EKAP adapter remains inactive; no TLS verification weakening is proposed.

### Other optional source probes

- `khgm_supply`: `adapter_missing_or_invalid`.
- `deu_hospital_purchase`: `adapter_missing_or_invalid`.

Neither is among the seven runtime-configured production sources.

## Schedule and production access

- Deployment #214 provides actual SSH, remote checkout, Docker and public HTTPS health evidence; this is stronger than assuming access from the local development environment.
- The VPS weekday 09:00/17:00 collection configuration is installed by the deployment's `enable_live_collection.sh` step. The current deployment run's exact-SHA and health checks succeeded.
- A sustained sequence of successful five-minute scheduled runs is not established by the single latest deployment ledger. The pre-deploy push race in run #170 must be removed before interpreting every push-triggered scan as post-deploy.
- The public endpoint used by the workflow is `https://89.251.18.186/api/health`; the deployment job verified it against the expected SHA.

## Next work

1. Merge PR #91 only after its current green checks remain green; its two sources stay disabled and adapter-free.
2. Remove the five-minute workflow's push-triggered pre-deploy scan or gate it behind successful deployment; retain the five-minute schedule and manual dispatch.
3. Verify a post-deploy five-minute run and the VPS 09:00/17:00 ledger entries as separate cadence evidence.
4. Test Bilecik and Sivas İSM pagination, attachment extraction and repeatable retrieval before adapter implementation.
5. Keep EKAP disabled until the TLS handshake behavior is understood on the same runner/VPS without weakening certificate verification.
6. Expand the Gazi independent ground-truth sample and create a separate dedup duplicate/non-duplicate benchmark.
7. Continue nationwide official endpoint discovery without counting target-only institutions as sources.
