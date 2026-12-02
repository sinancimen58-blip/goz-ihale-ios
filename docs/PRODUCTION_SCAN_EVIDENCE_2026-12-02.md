# Gözİhale — production deployment and collection evidence (2026-12-02)

**Evidence reviewed:** 2026-12-02 06:08 Europe/Istanbul  
**Current main SHA:** `67fc0cd75fb80bca60db8b15d4ca6a5504b92481`  
**Application-code SHA deployed:** `9ad0960dc7bf2fe6a9c9e9a0e2de47b2d32af6f6`  
**Main delta after deployed SHA:** one documentation-only file from PR #72; no application code changed.

## Main, PR and CI verification

- PR #72 (source-discovery triage) merged as `67fc0cd75fb80bca60db8b15d4ca6a5504b92481`.
- PR #72 changed only `docs/SOURCE_DISCOVERY_2026-12-02_TRIAGE.md` (53 additions, no deletions).
- PR #72 backend CI run #645 passed, including tests, operational-script validation, Docker Compose validation and backend image build.
- Post-merge main backend CI run #646 passed: **307 tests passed, 3 warnings**; operational scripts, Docker Compose configuration and Docker image build all completed successfully.
- No open PRs were present after PR #72 merged.

Links:
- PR #72: https://github.com/sinancimen58-blip/goz-ihale-ios/pull/72
- Main commit: https://github.com/sinancimen58-blip/goz-ihale-ios/commit/67fc0cd75fb80bca60db8b15d4ca6a5504b92481
- Main CI #646: https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46800503748

## Deployment verification — run #201

GitHub Actions deployment run #201 deployed application commit `9ad0960dc7bf2fe6a9c9e9a0e2de47b2d32af6f6` to the VPS. The deployment job and its post-deployment HTTPS verification completed successfully.

The public HTTPS health response confirmed:
- `status=ok`
- `deployment_sha=9ad0960dc7bf2fe6a9c9e9a0e2de47b2d32af6f6`
- `primary_db=ok`
- `ingestion_db=ok`
- `scan_ledger_db=ok`
- `live_collection_configured=true`
- `sources_with_runs=7`
- latest source status counts: 6 success, 1 error

The deployment log also records that its initial live-collection step encountered the Bezmialem source error. The subsequent exact-SHA HTTPS health check passed. Therefore the deployment is verified, but this does not mean all seven sources were healthy.

Run: https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46781021518

PR #72 subsequently added only a documentation file. The deployed application-code tree is therefore unchanged from the current main application code, although the full main commit SHA is now one documentation-only commit ahead of the deployed SHA. No new application deployment is claimed for that documentation-only change.

## Latest production collection — scheduled run #155

Run #155 executed after deployment on application SHA `9ad0960dc7bf2fe6a9c9e9a0e2de47b2d32af6f6`. The VPS live-collection command ran and wrote seven source results to the persistent scan ledger.

| Source | Status | Fetched | Relevant | New |
|---|---|---:|---:|---:|
| KHGM central notices | success | 190 | 1 | 0 |
| DMO | success | 96 | 0 | 0 |
| Pamukkale University Hospital | success | 151 | 0 | 0 |
| Türk Kızılay | success | 28 | 0 | 0 |
| Bezmialem | error | 0 | 0 | 0 |
| İstanbul Yeni Yüzyıl University e-tender | success | 25 | 0 | 0 |
| Sivas Cumhuriyet CÜBAP | success | 95 | 0 | 0 |

Totals:
- **6 successful sources / 7**
- **585 fetched items**
- 1 relevant KHGM notice, already present and unchanged
- 0 new notices, 0 updated notices
- Telegram dispatch sent 0 new messages; pending 0, failed 0

The workflow concluded with failure because Bezmialem was the one failed source. This is a source-level collection failure, not a failed deployment or failed API health check.

Run: https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46794788365

## Current source KPI snapshot

Counts were read from main files and the deployment/runtime evidence. These dimensions must remain separate.

| KPI | Evidence-backed value |
|---|---:|
| Source registry definitions | 111 |
| Public-access verified | 57 |
| Source catalogue entries | 72 |
| Adapter implementation (`official_html`) | 7 |
| Runtime-configured source keys | 7 |
| Latest production scan | 6/7 success; 1 error |
| Independent recall benchmark | Gazi only: 8 manually reviewed relevant notices; 0/8 capture, 0/8 end-to-end; 8 false negatives |
| Dedup benchmark | Not measured |

The Gazi benchmark is source-specific and is not a nationwide recall estimate. Precision is not measurable from this sample. No deduplication ratio is claimed.

Target inventory is separate from source count: **91 institutions**, 55 marked source-catalogued and 36 target-only. Target-inventory institutions are not additional source definitions.

## Failure diagnostics

### Bezmialem

Production run #155:
- Status: error
- Fetch: 0
- Retry count: 2
- Duration: approximately 13 seconds
- Sanitized error: `gaierror errno=-2 — Name or service not known`

The same day's isolated CI diagnostics resolved `bezmialem.edu.tr` to `84.51.3.104`. Default TLS and TLS 1.2 succeeded; TLS 1.3 returned a handshake failure. This supports an intermittent resolver/host-path issue but does not establish the VPS resolver's root cause. Do not change the source URL or enable a workaround without direct resolver evidence.

### EKAP

The isolated CI probe resolved `ekap.kik.gov.tr` to `94.55.123.183`, but default TLS, TLS 1.2 and TLS 1.3 all returned `SSLV3_ALERT_HANDSHAKE_FAILURE`. EKAP is not in the seven-source production allowlist and no production scan success is claimed.

### Other smoke-only failures

Isolated source smoke run #186 reported `khgm_supply` and `deu_hospital_purchase` as `adapter_missing_or_invalid`. They are not counted as configured or production-scanned sources.

Source smoke run: https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46781021523

## Discovery re-checks — no duplicate source added

The 2 December public-source review re-opened existing official listings:
- Yüreğir State Hospital's current official listing contains ophthalmic drape/eye-pad, fako cassette and eye-lens procurement entries. The source already exists in the registry, catalogue and target inventory; no duplicate key or target row was added. https://yuregirdh.saglik.gov.tr/TR-1580608/dogrudan-temin-ilanlar.html
- Konya Numune Hospital's direct-purchase listing is already present in the registry, catalogue and target inventory; no duplicate was added. https://konyanumunedh.saglik.gov.tr/TR-1516824/dogrudan-temin-ilanlari.html
- Dr. Ekrem Tok Hospital's official listing is already represented by the existing `dr_ekrem_tok_purchase` registry key; no second source key was created. https://ekremtokrsh.saglik.gov.tr/TR-402815/dogrudan-temin-ilanlari.html

These re-checks add item-level relevance evidence, not new source definitions, adapters, configuration or production scans.

## Limitations and next actions

1. Inspect VPS resolver configuration and compare resolver/upstream responses for Bezmialem before changing retry or DNS behavior.
2. Continue EKAP TLS protocol/cipher/handshake investigation; keep it out of production configuration until a stable request succeeds.
3. Validate direct listing and attachment behavior for catalog-only sources before implementing adapters.
4. Expand independently reviewed recall ground truth beyond the Gazi sample.
5. Build an adjudicated duplicate-pair dataset before reporting dedup quality.

This evidence does not establish nationwide recall, precision or deduplication quality.
