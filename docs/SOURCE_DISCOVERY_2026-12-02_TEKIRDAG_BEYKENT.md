# Source discovery — Tekirdağ Metropolitan Municipality and Beykent University Hospital

**Review date:** 2026-12-02  
**Baseline main:** `1c2e6fb9a7c827ba65ceef239e90342987b26a78`  
**Decision:** add two distinct official source candidates; implement no adapters.

## 1. Tekirdağ Metropolitan Municipality — public listing verified

- Official index: https://www.tekirdag.bel.tr/ihale_ve_duyurular
- The municipality page has separate sections for 4734 tenders and direct procurements.
- The current direct-procurement list includes notice **26DT2442791**, “Sarf malzeme alınması işi”, published 2026-12-02, with offer deadline **2026-12-08 11:00**. The listing assigns it to the **Sağlık ve Sosyal Hizmetler Dairesi Başkanlığı**.
- The page explicitly directs e-offers to EKAP. This is a distinct municipal announcement/index endpoint, but not a separate e-procurement transaction platform; matching against EKAP is required to avoid duplicate notices.
- Classification: `public_access_status=verified`; adapter none; disabled; not configured; no production scan.

## 2. İstanbul Beykent University Faculty of Medicine Hospital — catalog-only

- Official tender index: https://www.beykent.edu.tr/ihaleler
- Official-domain indexed results show hospital procurement notices including:
  - **2026/0033** — HD video endoscopy device, 22 May 2026: https://lisansustu.beykent.edu.tr/duyurular/detay/istanbul-beykent-universitesi-tip-fakultesi-hastanesi-hd-video-endoskopi-cihaz-alimi
  - **2026/0031** — medical consumables, 29 April 2026: https://lisansustu.beykent.edu.tr/duyurular/detay/medikal-sarf-malzeme-alimi-ihalesi-
  - **2026/0032** — hospital medicines, 29 April 2026: https://iibf.beykent.edu.tr/duyurular/detay/istanbul-beykent-universitesi-tip-fakultesi-hastanesi-ilac-alimi-ihalesi
- The official index itself could not be directly fetched in this review environment. The dated official-domain detail pages and search-indexed listing support a discovery lead, but do not prove repeatable access to the index, pagination, attachment retrieval or feed continuity.
- Classification: catalog-only; `public_access_status=not_verified`; adapter none; disabled; not configured; no production scan.

## Duplicate and conflict control

- Checked the current registry, source catalogue and target inventory before editing.
- No existing `tekirdag_municipal_purchase` or `beykent_university_hospital_procurement` source key was found.
- The `bb_tekirdag` target row already existed as target-only and was promoted in place; no duplicate target was added.
- No Beykent hospital target or source key existed; one new target row and one source key were added.
- Existing national EKAP remains the bidding platform referenced by Tekirdağ notices; this municipal index is tracked separately with explicit cross-source dedup warning.

## Seven source KPIs after this discovery

| KPI | Before | After | Change |
|---|---:|---:|---:|
| Registry source definitions | 119 | 121 | +2 |
| Official source catalogue entries | 82 | 84 | +2 |
| Aggregator catalogue entries | 2 | 2 | 0 |
| Public-listing verified | 64 | 65 | +1 |
| Adapter implemented | 7 | 7 | 0 |
| Runtime configured | 7 | 7 | 0 |
| Target institutions | 101 | 102 | +1 |
| Source-catalogued targets | 64 | 66 | +2 |
| Target-only institutions | 37 | 36 | -1 |

The source catalogue count excludes the two non-official aggregators when reporting official entries. Target institutions are not counted as sources.

### Regular successful scans

Seven sources remain runtime-configured. After this discovery began, main deployment workflow #217 completed successfully for exact SHA `1c2e6fb9a7c827ba65ceef239e90342987b26a78`. Its public HTTPS health check verified API status OK and all three storage checks (primary DB, ingestion DB, scan ledger DB) OK. The live production ledger exposed seven latest source runs, all successful, completed at 2026-12-02 09:49:34 UTC (12:49:34 Europe/Istanbul): 709 records fetched, one relevant notice, zero new and zero updated. The deployment SHA is the PR base main, not this PR head; the new source entries have not been deployed or scanned.

### Independent recall benchmark

Gazi historical ground truth remains 8 independently reviewed notices: capture recall 0/8, end-to-end recall 0/8, eight false negatives; precision is not measurable from this sample. This is a Gazi-specific coverage-gap sample, not a nationwide recall estimate.

### Dedup benchmark

Not measured. No independently adjudicated duplicate/non-duplicate truth set is available, so no dedup percentage is reported. Tekirdağ's EKAP-referenced notices are an explicit cross-source dedup candidate.

### Failures and reasons

- EKAP: DNS resolves to 94.55.123.183, but both environment/direct HTTPS probes and TLS default, TLS 1.2 and TLS 1.3 fail with `SSLV3_ALERT_HANDSHAKE_FAILURE`. Keep it inactive; do not disable certificate verification.
- Bezmialem: the primary host `bezmialem.edu.tr` resolves to 84.51.3.104, returns HTTP 200 and negotiates TLS 1.2; its TLS 1.3 probe fails. DNS diagnostics found two unresolved secondary subdomains, `arsiv.bezmialem.edu.tr` and `tahsilat.bezmialem.edu.tr`. The collector encountered and skipped the linked `arsiv` URL; `tahsilat` was a probe candidate, not a fetched page link. Main production scan #1610 fetched 117 records; isolated CI smoke #226 also fetched 117.
- Optional `khgm_supply` and `deu_hospital_purchase`: adapter missing/invalid in the latest recorded source-smoke evidence.
- VPS SSH, public HTTPS and live scan-ledger access were verified by successful deployment workflow #217 for base main SHA `1c2e6fb`; repeat this verification after the catalogue PR is merged and deployed.

## Implementation gate

No adapter was added. Before implementing either source, verify repeatable direct retrieval, listing row structure, pagination, attachment links, update behavior and terms. For Tekirdağ, implement cross-source identity matching with EKAP notice numbers before enabling any collector. For Beykent, first restore direct index access and confirm the full active/passive notice list.
