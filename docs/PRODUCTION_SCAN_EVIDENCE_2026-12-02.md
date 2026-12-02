# Gözİhale — production deployment and collection evidence (2026-12-02, refreshed)

**Evidence reviewed:** 2026-12-02 08:24 Europe/Istanbul  
**Current main SHA:** `09d64b25b2554253b63a534f2e5c32aa4b2bd3f5`  
**Latest production backend SHA:** `b8649ec7f75de67060e57c20a484e0db224d25a3`

Main is one workflow-only commit ahead of the deployed backend: PR #77 changes only `.github/workflows/five-minute-collection.yml`. The backend/source registry content deployed by run #203 matches the backend content on main.

## Main, PR and CI

- PR #76 (Burhaniye State Hospital official open-tender source) merged as `b8649ec7f75de67060e57c20a484e0db224d25a3`.
- PR #77 (bounded retry for pre-session SSH connection failures) merged as `09d64b25b2554253b63a534f2e5c32aa4b2bd3f5`.
- No open PRs remained after PR #77 merged.
- Main backend CI #658: 309 tests passed, 3 warnings; operational script validation, Docker Compose validation and backend Docker build passed.
- PR #77 backend CI #657: 309 tests passed, 3 warnings; Docker Compose validation and backend Docker build passed.
- Main official-source smoke #192 completed successfully. This means required sources passed; it does not mean all optional probes passed.
- PR #76 backend CI #655: 309 tests passed; PR source smoke #191 completed successfully.

Evidence:
- [PR #76](https://github.com/sinancimen58-blip/goz-ihale-ios/pull/76)
- [PR #77](https://github.com/sinancimen58-blip/goz-ihale-ios/pull/77)
- [Main backend CI #658](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46816686342)
- [Main source smoke #192](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46816306600)
- [PR #77 backend CI #657](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46816553520)

## Production deployment

Deployment run #203 completed successfully and verified the exact deployed SHA:

`b8649ec7f75de67060e57c20a484e0db224d25a3`

Public HTTPS health returned:
- API status: `ok`
- Primary DB: `ok`
- Ingestion DB: `ok`
- Scan ledger DB: `ok`
- Live collection configured: `true`
- Seven sources with scan runs.

The deployment workflow used SSH to fetch and check out the exact main SHA on the VPS, ran the live collection/coverage audit, and then verified public HTTPS health against that exact SHA. This is workflow-log evidence of VPS SSH and live ledger access; it is not a claim that a separate interactive SSH session was opened from the chat environment.

Important qualification: the remote deploy/auxiliary step returned non-zero because the live scan had one source error and the HTTPS setup script logged `error: unable to contact snap store`. The workflow is configured to continue to the public HTTPS health verification after that step. Exact-SHA health and all three storage checks passed. The existing public HTTPS endpoint remained healthy. The last successful Certbot renewal dry-run was deployment #202, where the log reported no Certbot updates and all simulated renewals succeeded. Run #203 did not establish a new Certbot renewal dry-run because Snap Store access failed.

Evidence:
- [Deployment #203](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46816306561)
- [Previous successful Certbot dry-run, deployment #202](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46801269889)

## Production scan ledger

Latest observed live collection after PR #77 merge: push-triggered run #160, 2026-12-02 05:23:20 UTC (08:23:20 Europe/Istanbul).

| Source | Fetched | Relevant | New | Updated | Status |
|---|---:|---:|---:|---:|---|
| KHGM Central | 190 | 1 | 0 | 0 | success |
| DMO | 96 | 0 | 0 | 0 | success |
| Pamukkale University Hospital | 151 | 0 | 0 | 0 | success |
| Turkish Red Crescent | 28 | 0 | 0 | 0 | success |
| Bezmialem | 0 | 0 | 0 | 0 | error |
| Yeni Yüzyıl University | 25 | 0 | 0 | 0 | success |
| Sivas Cumhuriyet CÜBAP | 95 | 0 | 0 | 0 | success |
| **Total** | **585** | **1** | **0** | **0** | **6/7 success** |

The one relevant KHGM notice was already stored and unchanged. No new production notice or update was created. Telegram outbox: pending 0, failed 0; this run dispatched 0 new messages.

- [Push-triggered live collection #160](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46816686289)

## Five-minute cadence and SSH transport

The GitHub Actions five-minute schedule did fire: scheduled run #157 started at 2026-12-02 04:39:19 UTC. It failed before opening an SSH session with a port-22 connection timeout. It did not run a source scan.

Push-triggered run #158 subsequently established SSH and ran the scan; it failed at the application level because Bezmialem returned a source error.

PR #77 added a bounded retry for explicit pre-session SSH transport errors only:
- 20-second connect timeout;
- one SSH connection attempt per try;
- maximum three attempts for connection timeout/refused/no-route/network-unreachable errors;
- no retry after a session is established or when the remote scan exits non-zero, avoiding duplicate scans and alert dispatch.

After PR #77 merged, push-triggered run #160 established SSH on its first attempt. The retry branch was therefore not exercised in that run. The latest scheduled run #157 still demonstrates that scheduled transport failures can occur; regular five-minute cadence reliability is not yet proven by a sustained run sample.

Deployment #203 also logged installation of the VPS weekday cron at 09:00 and 17:00 Europe/Istanbul. The GitHub five-minute schedule and the VPS weekday cron are separate schedules.

Evidence:
- [Scheduled run #157 — SSH timeout](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46811412348)
- [Push run #158](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46816306662)
- [Post-PR #77 push run #160](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46816686289)

## Source diagnostics and failures

### Bezmialem

- CI source smoke #192 resolved DNS to `84.51.3.104`.
- Default TLS and TLS 1.2 succeeded, negotiating TLS 1.2 with cipher `ECDHE-RSA-AES256-SHA384`.
- TLS 1.3 handshake failed.
- Production scans #203 and #160 returned `gaierror errno=-2: Name or service not known`, with two collector retries and zero fetched records.

The CI runner can resolve the host while the production collector cannot. This points to a VPS-side or path-specific resolver problem, but the exact resolver/upstream root cause has not yet been proven.

### EKAP

- DNS resolved to `94.55.123.183`.
- Default TLS, TLS 1.2 and TLS 1.3 all failed with `SSLV3_ALERT_HANDSHAKE_FAILURE`.
- EKAP remains inactive as a production adapter.

### Other optional source probes

- `khgm_supply`: `adapter_missing_or_invalid`.
- `deu_hospital_purchase`: `adapter_missing_or_invalid`.

These are not part of the seven runtime-configured production sources.

## Source KPIs (main)

| KPI | Current |
|---|---:|
| Registry records | 112 |
| Public-access verified | 58 |
| Official source catalogue entries | 72 |
| Aggregator catalogue entries | 2 |
| Implemented adapters | 7 |
| Runtime-configured sources | 7 |
| Latest production scan | 6/7 success |
| Gazi capture recall | 0/8 |
| Gazi end-to-end recall | 0/8 |
| Gazi false negatives | 8 |
| Dedup benchmark | Not measured |

Target inventory is separate from source counts: 91 institutions, 56 source-catalogued and 35 target-only. Target institutions are not counted as sources.

The Gazi recall sample consists of eight independently reviewed historical Gazi notices. It is a source-specific coverage-gap sample, not a nationwide recall estimate. Precision cannot be measured from this sample. No dedup ratio is reported because an independent duplicate/non-duplicate ground-truth benchmark has not been built.

## Source discovery

PR #76 added the Burhaniye State Hospital official open-tender listing as a separate source, reusing the existing institution target row. The official open-tender page contains the 2026/2094083 notice for 26 medical-supply items, with tender date 2026-12-15 at 11:00. The hospital's separate 22/d and 22/f direct-purchase page points users to EKAP; no independent direct-purchase feed or adapter is claimed.

- [Burhaniye official open-tender listing](https://burhaniyedh.saglik.gov.tr/TR-1292487/acik-ihaleler.html)
- [2026/2094083 notice](https://burhaniyedh.saglik.gov.tr/TR-1636428/26-kalem-tibbi-sarf-malzeme-alimi-yapilacaktir-ihale-kayit-no-20262094083.html)

Other candidates rechecked during this review were already present in the registry/target inventory or did not pass direct-endpoint verification:
- Kilis State Hospital direct-purchase listing is already catalogued. Its page displays a 2026-11-30 page date, but the latest visibly dated entries are from 2026-07-23; an ophthalmic viscoelastic item is dated 2026-03-02. Public access is verified; fresh-feed continuity is not.
- Mersin University Hospital's dedicated corporate purchase listing is already in the registry and target inventory. Search indexing shows current purchase titles, but direct page fetch timed out in this review. No duplicate source was added.
- Adana Karşıyaka, Yüreğir, Seyhan and Dr. Ekrem Tok were already represented in the registry/catalogue; no duplicate keys were added.

## Next work

1. Run the next scheduled five-minute scans and confirm whether the new pre-session SSH retry is exercised and effective.
2. Diagnose Bezmialem from the VPS resolver/upstream DNS path, comparing `getent`, `resolvectl` and Python `getaddrinfo`.
3. Continue EKAP TLS protocol/certificate-chain investigation without enabling an unverified adapter.
4. Verify whether Snap Store access recovers and obtain a new Certbot renewal dry-run result.
5. Build the independent Gazi extraction/recall benchmark and a separate duplicate-pair ground-truth benchmark.
6. Continue duplicate-free official endpoint discovery; implement adapters only after direct endpoint behavior and terms are verified.
