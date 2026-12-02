# Gözİhale — current source coverage and production evidence

**Review time:** 2026-12-02 12:48 Europe/Istanbul  
**Main SHA before this discovery PR:** 1a61032620f206f9c591a973275cb4890311a154  
**Discovery branch:** discovery/beun-hospital-esatin-alma-2026-12-02

## Current repository, PR and CI state

- Main is 1a61032620f206f9c591a973275cb4890311a154.
- Repository open-PR search returned no open PR before this discovery branch.
- PR #91 (Bilecik EAH and Sivas İl Sağlık Müdürlüğü catalogue entries; Etimesgut target-only) is merged.
- PR #93 (shared non-cancelling concurrency group across VPS deployment and collection workflows) is merged as main commit 1a61032.
- PR #91 final-head backend CI #697: **331 passed, 3 warnings**. Operational-script validation, Docker Compose validation and backend image build passed.
- PR #91 final-head official-source smoke #222 completed successfully. The required probes passed; optional EKAP remains a TLS failure, and optional khgm_supply / deu_hospital_purchase probes remain adapter_missing_or_invalid.
- PR #93 backend CI #699 completed successfully. Its test job, operational-script validation, Docker Compose validation and backend image build all passed. This was a workflow-serialization change; it did not run a production deployment.
- BEUN discovery PR #94 backend CI #701 completed successfully: **332 passed, 3 warnings**. Operational-script validation, Docker Compose validation and backend image build passed.
- BEUN discovery PR #94 official-source smoke #224 completed successfully. The required probes passed; Gazi IHSIS returned HTTP 200 with eye-clinic and notice markers; Bezmialem fetched 117 records while a DNS-failed secondary archive link was skipped. Optional EKAP still reports a TLS handshake failure, and optional khgm_supply / deu_hospital_purchase remain adapter_missing_or_invalid.
- These are CI-runner checks, not a production deployment or a fresh VPS scan-ledger verification.

Evidence:
- [Main commit 1a61032](https://github.com/sinancimen58-blip/goz-ihale-ios/commit/1a61032620f206f9c591a973275cb4890311a154)
- [PR #91](https://github.com/sinancimen58-blip/goz-ihale-ios/pull/91)
- [PR #93](https://github.com/sinancimen58-blip/goz-ihale-ios/pull/93)
- [Backend CI #697](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46850038034)
- [Official-source smoke #222](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46850038036)
- [Backend CI #699](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46851537128)
- [BEUN discovery PR #94](https://github.com/sinancimen58-blip/goz-ihale-ios/pull/94)
- [BEUN backend CI #701](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46854369349)
- [BEUN official-source smoke #224](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46854369474)

## Production verification boundary

The latest repository-recorded production deployment is still deployment #214, which checked out backend SHA 72424fa31e1470e0cdfb5320e983a110fdadde4e. That is older than current main 1a61032.

Historical deployment #214 evidence recorded:
- VPS SSH preparation and exact-SHA checkout succeeded.
- Backend Docker image build and API container start succeeded.
- Public HTTPS /api/health returned ok for SHA 72424fa; primary DB, ingestion DB and scan-ledger DB checks were ok.
- Live collection was configured for weekday 09:00 and 17:00 Europe/Istanbul.
- Deployment scan ledger recorded seven source runs, all successful.

Historical scheduled run #171 (2026-12-02 09:18 UTC / 12:18 Europe/Istanbul) recorded:
- 7/7 configured sources successful.
- 709 records fetched, one relevant notice, zero new and zero updated.
- Bezmialem fetched 117 records successfully after the secondary-link DNS-failure fix.

**Current access blocker:** this review could not retrieve fresh evidence from the VPS SSH path, public https://89.251.18.186/api/health, public /api/scan-summary, or the current live scan ledger. Therefore deployment #214 and run #171 are historical evidence only; do not claim that current main 1a61032 (or this discovery PR) is deployed, and do not present CI smoke as production. No deployment was initiated by this PR.

## Seven source KPIs

The counts below distinguish source definitions, official catalogue entries, public-listing verification, adapters, runtime configuration, target inventory and production scan evidence. Target institutions are not counted as sources.

| KPI | Main baseline before BEUN PR | BEUN PR branch | Interpretation |
|---|---:|---:|---|
| 1. Real source discovery | 118 registry definitions; 81 official catalogue entries + 2 aggregators | 119 registry definitions; 82 official catalogue entries + 2 aggregators | +1 official e-purchasing endpoint candidate; still catalog-only |
| 2. Public listing access | 64 registry sources verified | 64 verified | BEUN destination remains not_verified; no public listing rows confirmed |
| 3. Adapter implementation | 7 | 7 | No adapter added |
| 4. Regular successful scans | 7 runtime-configured sources; last repository-recorded production sample 7/7 success (#171) | unchanged | Current VPS ledger not accessible in this review; 7/7 is historical, not a fresh live claim |
| 5. Independent ground-truth recall | Gazi: 0/8 capture recall; 0/8 end-to-end recall; 8 false negatives; precision not measurable | unchanged | Source-specific Gazi gap sample only, not a nationwide recall estimate |
| 6. Dedup benchmark | Not measured | Not measured | No independently reviewed duplicate/non-duplicate truth set; no ratio reported |
| 7. Failures and reasons | Historical production run #171: 0 source errors; optional diagnostics below | unchanged | Current ledger unavailable, so current failures cannot be certified |

Target inventory (separate from source counts):
- Main baseline: 100 institutions — 63 source-catalogued, 37 target-only.
- BEUN PR branch: 101 institutions — 64 source-catalogued, 37 target-only.
- The BEUN target is source-catalogued but its linked portal is not public-listing verified.

### Gazi recall boundary

The benchmark contains eight independently reviewed historical Gazi notices. The collector captured 0/8 and end-to-end recall is 0/8, with eight false negatives. Precision cannot be measured from this sample. This is a Gazi-specific coverage-gap sample and must not be generalized to nationwide recall.

### Bezmialem diagnosis

The primary bezmialem.edu.tr host resolved to 84.51.3.104; its root page returned HTTP 200 and TLS 1.2 succeeded. TLS 1.3 failed. Two linked secondary hosts, arsiv.bezmialem.edu.tr and tahsilat.bezmialem.edu.tr, failed DNS with gaierror errno=-2. The generic official-HTML adapter previously allowed one secondary DNS failure to abort the whole source. PR #90 changed the link loop to skip only DNS-failed secondary links while preserving strict root URL validation and TLS certificate verification. Official-source smoke #222 logged the skipped archive subdomain and Bezmialem completed successfully with 117 fetched records. This resolves the previously observed source-level failure for the current collector path; the two secondary subdomains remain unavailable.

### EKAP diagnosis

ekap.kik.gov.tr DNS resolved to 94.55.123.183, but HTTP/TLS probes failed in environment and direct modes with SSLV3_ALERT_HANDSHAKE_FAILURE under default TLS, TLS 1.2 and TLS 1.3. This is a TLS handshake failure, not a DNS failure. EKAP remains inactive; do not weaken certificate verification.

### Other optional probes

- khgm_supply: adapter_missing_or_invalid.
- deu_hospital_purchase: adapter_missing_or_invalid.
- Neither is among the seven runtime-configured production sources.

## New official endpoint candidate — BEUN hospital

- Official homepage: https://hastane.beun.edu.tr/
- Official homepage navigation exposes **E-Satınalma İhale İlanları**, linking to https://hastaneweb.beun.edu.tr/HbysWeb/ESatinAlma/Ihaleler.aspx.
- The official hospital homepage also lists Göz Hastalıkları.
- The linked portal could not be retrieved in the public web check. No public notice rows, pagination, attachments or recurring feed were verified.
- It is therefore catalog-only, disabled, adapter-free, unconfigured and not public-access verified.

The Medicana supplier-registration form remains a separately tracked supplier-onboarding lead, not a public tender feed; it was not re-added or promoted in this sprint.

## Next concrete work

1. Obtain authorized read-only access to the BEUN e-purchasing destination and verify whether it exposes a public listing, authentication requirement, dated notice rows, detail links and attachments.
2. Continue source discovery against target-only university, city and public hospitals; add only official endpoints with evidence and preserve target-only classification when no listing exists.
3. Re-establish current VPS SSH / health / scan-summary / scan-ledger evidence before reporting live production status.
4. Keep EKAP inactive until the TLS handshake failure is understood without disabling certificate verification.
5. Build a larger independently reviewed Gazi ground-truth sample and a separate dedup truth set before publishing any recall or dedup percentages.
6. Implement adapters only after endpoint behavior, pagination, attachments and repeat retrieval are verified.
