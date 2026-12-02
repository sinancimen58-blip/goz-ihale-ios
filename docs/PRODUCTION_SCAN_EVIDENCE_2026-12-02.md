# Gözİhale — production deployment and source coverage evidence

**Evidence reviewed:** 2026-12-02 09:34 Europe/Istanbul  
**Main SHA:** `e044aff928bbaa969383aec282695ed0b8cc6ddb`  
**Latest production backend SHA:** `0b893a7c7bf8ed6d028d87a9f4d38c3670a415fe`

## Main, PR and CI

- Main is now `e044aff`, which merges PR #80 and adds the İzmir Provincial Health Directorate source as disabled/catalog-only.
- PR #81 is the current documentation-evidence refresh. No other open code PR is recorded in this snapshot.
- Main backend CI #662: 312 tests passed, 3 warnings; operational script validation, Docker Compose validation and backend Docker image build passed.
- Main official-source smoke #194 completed successfully. This workflow result does not mean every optional source probe succeeded.
- PR #79 backend CI #661: 312 tests passed; Docker Compose and backend image build passed.
- PR #79 official-source smoke #193 completed successfully.

Evidence:
- [Main commit](https://github.com/sinancimen58-blip/goz-ihale-ios/commit/0b893a7c7bf8ed6d028d87a9f4d38c3670a415fe)
- [PR #79](https://github.com/sinancimen58-blip/goz-ihale-ios/pull/79)
- [Main backend CI #662](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46823703152)
- [Main official-source smoke #194](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46823703111)

## Production deployment #204

Deployment #204 completed successfully and verified the exact main SHA:

`0b893a7c7bf8ed6d028d87a9f4d38c3670a415fe`

The deployment log shows:
- VPS SSH secrets and SSH preparation succeeded.
- The VPS fetched `origin/main` and checked out the exact SHA above.
- The backend image was rebuilt and the API container recreated.
- The live collection script ran and wrote seven source-ledger rows.
- Nginx configuration test succeeded.
- Certbot renewal dry-run succeeded: all simulated renewals succeeded.
- Public HTTPS health returned API `ok`, the exact deployment SHA and all three storage checks `ok`.

Health payload:
- `deployment_sha`: `0b893a7c7bf8ed6d028d87a9f4d38c3670a415fe`
- `primary_db`: `ok`
- `ingestion_db`: `ok`
- `scan_ledger_db`: `ok`
- `live_collection_configured`: `true`
- `sources_with_runs`: 7
- latest statuses: 6 success, 1 error.

The deployment workflow completed successfully. This does not mean all seven source collectors succeeded; Bezmialem remained a source-level error.

Evidence:
- [Deployment #204](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46823703283)

The deployment job's pre-deploy test step reported 285 tests passed, 3 warnings. Main CI #662 separately reported 312 tests passed, 3 warnings. Both Docker build/configuration steps passed.

## Latest production scan ledger — deployment #204

| Source | Fetched | Relevant | New | Updated | Unchanged | Status |
|---|---:|---:|---:|---:|---:|---|
| KHGM Central | 190 | 1 | 0 | 0 | 1 | success |
| DMO | 96 | 0 | 0 | 0 | 0 | success |
| Pamukkale University | 151 | 0 | 0 | 0 | 0 | success |
| Turkish Red Crescent | 28 | 0 | 0 | 0 | 0 | success |
| Bezmialem | 0 | 0 | 0 | 0 | 0 | error |
| Yeni Yüzyıl University | 25 | 0 | 0 | 0 | 0 | success |
| Sivas Cumhuriyet CÜBAP | 95 | 0 | 0 | 0 | 0 | success |
| **Total** | **585** | **1** | **0** | **0** | **1** | **6/7 success** |

The one relevant KHGM record was already stored and unchanged. No new production notice or update was created.

Telegram:
- configured: true
- outbox before dispatch: pending 0, sending 0, sent 1, failed 0
- dispatch: sent 0, failed 0, pending 0

The deployment's local scan-ledger summary and public HTTPS `/api/scan-summary` agreed on seven sources, six successes and one error.

## Source KPIs — main only

The main registry and source catalogue were counted separately. Institution targets are not counted as sources.

| KPI | Main value |
|---|---:|
| Registry records | 114 |
| Official source-catalogue entries | 74 |
| Aggregator catalogue entries | 2 |
| Public-access verified | 60 |
| Adapter implemented | 7 |
| Runtime configured | 7 |
| Latest production scan | 6/7 success |
| Latest source failures | 1 (Bezmialem) |
| Gazi capture recall | 0/8 |
| Gazi end-to-end recall | 0/8 |
| Gazi false negatives | 8 |
| Gazi precision | Not measurable |
| Dedup benchmark | Not measured |

Target inventory (separate):
- 93 institutions
- 58 source-catalogued
- 35 target-only
- no target institution is added to the source count merely because it is in the inventory.

The Gazi benchmark contains eight independently reviewed historical Gazi notices. It is a source-specific coverage-gap sample, not a nationwide recall estimate. No dedup ratio is reported because an independently reviewed duplicate/non-duplicate ground-truth set has not been built.

## Source discovery after main

PR #80 merged as main commit `e044aff928bbaa969383aec282695ed0b8cc6ddb`. It adds:
- +1 registry record: `izmir_ism_direct_purchase`
- +1 official source-catalogue entry
- +1 İzmir İl Sağlık Müdürlüğü target row
- no adapter, runtime configuration or production scan.

The new main SHA has not yet been verified on production. The latest exact-SHA production deployment remains #204 at `0b893a7c`; the İzmir source is disabled and therefore is not in the seven-source runtime allowlist.

Official evidence:
- [İzmir İl Sağlık Müdürlüğü purchase-announcements page](https://izmirism.saglik.gov.tr/TR-348666/)
- [Official direct-purchase page](https://izmirism.saglik.gov.tr/TR-156485/dogrudan-temin-ilanlari.html)
- [Embedded live listing](https://www.ism.gov.tr/Y_DogrudanTeminYayin.aspx)

The listing page was directly opened on 2026-12-02. It exposes current 2026 records with EKAP number, year, procurement group, method, title, deadline, status and attachment links. Page controls 1–10 are visible. Two sample PDF links were opened; one returned a text-readable one-page procurement record, while the other exposed no parsed text. Pagination postback, complete attachment extraction and recurring-feed continuity remain unverified. The source is disabled and catalog-only pending those checks.

PR #80 validation and merge evidence:
- [PR #80](https://github.com/sinancimen58-blip/goz-ihale-ios/pull/80) merged successfully as `e044aff`.
- [Backend CI #664](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46826267779): 313 tests passed, 3 warnings; operational script validation, Docker Compose validation and backend Docker build passed.
- [Official source smoke #196](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46826267778): workflow completed successfully. Required sources passed. Optional probes still showed EKAP TLS handshake failure and Bezmialem DNS error; `khgm_supply` and `deu_hospital_purchase` remained `adapter_missing_or_invalid`.
- These checks were completed on the final PR head before merge. They do not prove the new main SHA has been deployed.

## Bezmialem and EKAP diagnostics

### Bezmialem

Latest CI source smoke #195:
- DNS resolved to `84.51.3.104`.
- Default TLS and TLS 1.2 succeeded, negotiating TLS 1.2 with cipher `ECDHE-RSA-AES256-SHA384`.
- TLS 1.3 handshake failed.

Production deployment #204:
- collector returned `gaierror errno=-2: Name or service not known`
- two collector retries
- zero fetched records.

Code inspection of `backend/app/collector/official_html_adapter.py` found a likely explanation:
- `OfficialHTMLAdapter.collect()` calls `_validate()`, which resolves the host.
- The subsequent `urllib` opener performs the actual HTTPS request by hostname, causing a separate system DNS lookup; the earlier DNS cache is used for validation/link checks, not to pin the socket connection.
- Thus the diagnostic lookup can succeed while the later request lookup fails.

This is a code-supported hypothesis, not a fully proven VPS resolver root cause. Next test: instrument the collector's actual connection lookup and compare it with `getent`, `resolvectl` and Python `getaddrinfo` on the VPS. If pinning a resolved public IP is tested, preserve TLS SNI/Host and certificate verification; do not disable TLS validation.

### EKAP

Latest CI source smoke #195:
- DNS resolved to `94.55.123.183`.
- Default TLS, TLS 1.2 and TLS 1.3 all failed with `SSLV3_ALERT_HANDSHAKE_FAILURE`.
- Production adapter remains inactive.

Next test: compare `curl -v`, `openssl s_client` and Python/OpenSSL from the same runner, recording TLS version, cipher and certificate chain. Do not weaken certificate verification or enable an unverified adapter.

### Other optional source probes

- `khgm_supply`: `adapter_missing_or_invalid`.
- `deu_hospital_purchase`: `adapter_missing_or_invalid`.

Neither is among the seven runtime-configured production sources.

## SSH and schedule cadence

The GitHub workflow declares `*/5 * * * *`. Scheduled run #157 did fire on 2026-12-02 04:39:19 UTC but failed before establishing SSH with a port-22 connection timeout. Push-triggered runs #158, #160 and #161 later established SSH; #160 and #161 still failed at the application/source layer due to Bezmialem.

PR #77 added bounded retry for pre-session SSH transport errors only (20-second connect timeout, up to three attempts). It does not retry a remote scan after SSH is established, avoiding duplicate scans/alerts. The retry branch has not yet been observed executing in a live timeout case.

Deployment #204 logged installation of the VPS weekday cron for 09:00 and 17:00 Europe/Istanbul. This is separate from the GitHub five-minute schedule. A sustained five-minute scheduled-run sample is not yet available, and the 09:00 VPS cron's own ledger run was not independently isolated in this review.

## Next work

1. Verify the post-merge main CI and deploy `e044aff` to VPS; require public HTTPS health to report that exact SHA before claiming deployment.
2. Test İzmir listing pagination/postback and more attachment types before considering an adapter.
3. Diagnose Bezmialem's second DNS lookup from the VPS and test a safe SNI-preserving pinned-IP connection.
4. Compare EKAP TLS with curl/OpenSSL/Python on the same runner; keep adapter inactive until handshake behavior is understood.
5. Observe scheduled GitHub runs and verify the VPS 09:00/17:00 cron against live ledger entries.
6. Expand the Gazi independent ground-truth sample and build a separate dedup duplicate/non-duplicate benchmark.
7. Continue official endpoint discovery without duplicate registry/target rows; implement adapters only after endpoint behavior and access conditions are verified.
