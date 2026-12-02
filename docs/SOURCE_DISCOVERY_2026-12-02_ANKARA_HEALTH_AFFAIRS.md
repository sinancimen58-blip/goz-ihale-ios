# Ankara Büyükşehir Belediyesi Sağlık İşleri Dairesi — official procurement listing evidence (2026-12-02)

## Official endpoint

- Department listing: https://www.ankara.bel.tr/teskilat-semasi/saglik-isleri-dairesi-baskanligi-91
- Existing registry key reused: `ankara_municipal_health`
- Existing institution target reused: `bb_ankara`
- Institution: Ankara Büyükşehir Belediyesi, Sağlık İşleri Dairesi Başkanlığı

The official department page was directly opened on 2026-12-02. Its body contains dated procurement records attributed to the Health Affairs Department, with tender date, EKAP registration number, procurement type and a detail link.

## Directly observed records

- **2026/1974899** — Sürekli Glikoz Ölçüm Sensörü Alım; tender date 2026-11-10 11:30.
- **2026/1718510** — Kişisel Koruyucu Donanım, İş Elbisesi ve İş Ayakkabısı; tender date 2026-10-13 10:00.
- **2026/1558147** — Human Papilloma Virüs (HPV) Aşısı Alımı; tender date 2026-09-22 10:00.
- **2026/729363** — İlk Yardım Çantaları, Çanta Seti ve Tıbbi Sarf Malzeme Alımı; tender date 2026-06-09 10:00.

The detail page for the last example is https://www.ankara.bel.tr/ihaleler/detay/4054. It exposes the EKAP number, purchase description, quantities and delivery information.

The page is a public departmental tender listing/archive, not a separate transaction platform. The dates above are historical tender dates; this review does not claim that these tenders are still open.

## Registry and inventory treatment

- Existing `ankara_municipal_health` registry key reused; its generic municipality homepage URL was replaced with the directly verified Health Affairs Department listing.
- `public_access_status` promoted to `verified`.
- Existing `bb_ankara` institution row reused and mapped to `ankara_municipal_health`; no second institution target was added.
- One official source-catalogue entry added because this existing registry key was not yet represented there.
- Adapter: none.
- Enabled: false.
- Runtime configured: no.
- Production scan: none.

## Duplicate and conflict control

- No new registry key was created.
- The existing municipality-wide `ankara_municipal_purchase` listing remains a separate registry entry. It may expose some of the same tender records; match by EKAP registration number before treating records as distinct.
- EKAP TLS access is currently failing, so cross-source deduplication against EKAP has not been demonstrated.
- Existing `bb_ankara` row was updated in place; no duplicate target row.
- No matching open PR was present before the branch was created.

## Seven source KPIs

| KPI | Before | After | Change |
|---|---:|---:|---:|
| Registry source definitions | 121 | 121 | 0 |
| Official source catalogue | 84 | 85 | +1 |
| Aggregator catalogue | 2 | 2 | 0 |
| Public-listing verified | 65 | 66 | +1 |
| Adapter implemented | 7 | 7 | 0 |
| Runtime configured | 7 | 7 | 0 |
| Target institutions | 102 | 102 | 0 |
| Source-catalogued targets | 66 | 66 | 0 |
| Target-only institutions | 36 | 36 | 0 |

### Regular successful scans

The latest verified production deployment workflow (#218) deployed backend SHA `12179822bf65d2a0f39a6a6adf6b60d0986a3efb`. Its public HTTPS health response reported all three storage checks OK and seven source runs, all successful. The live scan summary reported 709 fetched links, one relevant existing notice, zero new records and zero updated records. The newly catalogued Ankara Health Affairs page was not part of that allowlist or scan.

### Independent recall benchmark

Gazi historical ground truth remains eight independently reviewed notices: capture recall 0/8, end-to-end recall 0/8, eight false negatives. Precision is not measurable from this sample. This is a Gazi-specific source-coverage gap, not a nationwide recall estimate.

### Dedup benchmark

Not measured. No independently adjudicated duplicate/non-duplicate truth set is available; no dedup percentage is reported.

### Failures and reasons

- EKAP DNS resolves to 94.55.123.183, but environment/direct HTTPS and TLS default, TLS 1.2 and TLS 1.3 probes fail with `SSLV3_ALERT_HANDSHAKE_FAILURE`. Keep it inactive and do not disable certificate verification.
- `khgm_supply` and `deu_hospital_purchase` remain unconfigured/adapter-incomplete in the latest source-coverage audit.
- Bezmialem was not investigated in this sprint under the current priority instruction.

## Adapter implementation gate

No adapter or runtime configuration was added. Before enabling collection, verify repeatable page retrieval, record-detail links, attachment semantics, update behavior and any pagination. Use EKAP registration numbers to reconcile the department list with the municipality-wide tender index and national EKAP records.
