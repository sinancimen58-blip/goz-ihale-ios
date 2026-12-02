# Çekmeköy Belediyesi — resmî satın alma kaynağı keşfi

**Review date:** 2026-12-02  
**Official index:** https://cekmekoy.bel.tr/guncel/ihaleler  
**Official medical-supplies detail:** https://cekmekoy.bel.tr/guncel/ihale/38-kalem-medikal-malzeme-alimi-isi-teknik-sartnamesi

## Directly observed evidence

The official “Güncel İhaleler” page was directly opened on 2026-12-02. It exposes:

- Date-range filters.
- Status filters (all, completed, ongoing, cancelled).
- Procurement-type filters, including direct procurement and goods purchases.
- Unit filters, including Sağlık İşleri Müdürlüğü.
- Detail and PDF links.
- Pagination through 81 pages.

The official detail page for **“38 Kalem Medikal Malzeme Alımı İşi”** identifies the unit as **Sağlık İşleri Müdürlüğü**, procurement type as **Doğrudan Temin**, tender date **2026-11-06**, and status **Tamamlandı**.

This confirms a public municipal procurement listing and a historical medical-supplies purchase. It does **not** prove that the sampled purchase was ophthalmology-specific.

## Registry and target treatment

- New registry key: `cekmekoy_municipal_purchase`.
- New official catalogue entry: yes.
- Existing matching registry key or target row: none found on main.
- New institution target: `bb_cekmekoy`.
- Public listing status: verified.
- Adapter: none.
- Enabled: false.
- Runtime allowlist: unchanged.
- Production scan: none.

## Adapter gate

Do not implement an adapter yet. Verify repeatable retrieval, page 2 navigation/postback behavior, detail fields, PDF attachment extraction, and list continuity first. Match any available EKAP registration number before treating a mirrored notice as a separate procurement.

## KPI delta on the PR branch

| KPI | Main before PR #97 | Combined PR branch | Change |
|---|---:|---:|---:|
| Registry definitions | 121 | 122 | +1 |
| Official source catalogue | 84 | 86 | +2 |
| Aggregator catalogue | 2 | 2 | 0 |
| Public-listing verified | 65 | 67 | +2 |
| Adapter implemented | 7 | 7 | 0 |
| Runtime configured | 7 | 7 | 0 |
| Target institutions | 102 | 103 | +1 |
| Source-catalogued targets | 66 | 67 | +1 |
| Target-only institutions | 36 | 36 | 0 |

The Ankara entry in the same PR reuses an existing registry key and target. Çekmeköy is the only new registry definition and target in this update.

## Operational evidence reviewed in this sprint

- Main HEAD at review: `e69d0851ecadb65d65c75ccfa6f04cc31da9a692`.
- Latest verified deployment: workflow #218, backend SHA `12179822bf65d2a0f39a6a6adf6b60d0986a3efb`; the one commit from deployment SHA to current main changes only the Tekirdağ/Beykent discovery evidence document.
- Deployment #218 verified public HTTPS health, primary DB, ingestion DB, and scan ledger DB.
- Latest live collection workflow #172: six of seven configured sources succeeded; Sivas CÜBAP returned an error. The successful sources fetched 614 links in aggregate; one existing relevant KHGM notice was observed, with no new or updated record.
- PR #97 backend CI #713 passed (335 tests, 3 warnings); Docker image build succeeded. The latest source smoke #233 failed because the required Sivas CÜBAP source returned HTTP 503. This failure is unrelated to the new municipal catalogue entries.
- The updated routine source-smoke workflow and TLS diagnostic no longer probe Bezmialem; its existing production allowlist is unchanged. CI #233 confirms that the routine probe now checks EKAP only.
- EKAP DNS resolves to 94.55.123.183, but environment and direct HTTPS probes fail during TLS handshake for default, TLS 1.2 and TLS 1.3. The diagnostic is non-blocking; certificate verification remains enabled.
- Gazi independent recall sample remains 0/8 capture recall, 0/8 end-to-end recall, eight false negatives; precision is not measurable from this sample.
- Dedup benchmark remains unmeasured; no ratio is reported.

Bezmialem is deliberately excluded from new investigation and changes in this sprint. EKAP's previously recorded TLS handshake failure remains unresolved and was not re-probed here.
