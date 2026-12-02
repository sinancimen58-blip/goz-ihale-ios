# İzmir İl Sağlık Müdürlüğü — direct-purchase source discovery (2026-12-02)

## Decision

Add `izmir_ism_direct_purchase` as a separate official public direct-purchase listing source. Reuse no existing institution row: the main registry only had the distinct İzmir Büyükşehir Belediyesi Eşrefpaşa Hospital entry, and the target inventory had no İzmir İl Sağlık Müdürlüğü row.

Keep this source disabled and catalog-only. Do not implement an adapter or add it to the runtime allowlist until pagination/postback behavior, attachment extraction and recurring-feed continuity are tested.

## Official evidence

1. İzmir İl Sağlık Müdürlüğü official page, section “Satın Alma İlanları”:
   https://izmirism.saglik.gov.tr/TR-348666/
2. Official “Doğrudan Temin İlanları” page:
   https://izmirism.saglik.gov.tr/TR-156485/dogrudan-temin-ilanlari.html
3. The official page embeds the live listing at:
   https://www.ism.gov.tr/Y_DogrudanTeminYayin.aspx

Direct listing review on 2026-12-02:

- The page opened and rendered a structured “DOĞRUDAN TEMİN İLAN LİSTESİ”.
- Columns include EKAP number, year, group, procurement method, work/item title, contact, offer deadline, status, cover letter, technical specification, unit-price form and result notice.
- Page 1 showed multiple 2026 notices with offer deadlines on 2026-12-01 and 2026-12-02, including EKAP number `26DT2408037`.
- Page controls 1–10 were visible.
- The page is embedded by the official İzmir Provincial Health Directorate page, so this is not an unrelated third-party aggregator.

## Scope and limitations

- This is an İzmir Provincial Health Directorate purchasing source, not the separate İzmir Metropolitan Municipality / Eşrefpaşa Hospital source.
- The sample notices reviewed are general provincial health procurement; no ophthalmology-specific purchase was confirmed in the sampled first-page rows.
- Page controls are visible, but the postback/pagination transition was not exercised.
- Two linked PDF attachment URLs were opened. One returned a text-readable one-page procurement record (including EKAP number, procurement method, offer deadline and item lines); the second PDF opened but exposed no parsed text. This confirms attachment reachability for samples, not reliable extraction across all document types.
- Recurring feed continuity, terms, adapter behavior and production scan are not verified.
- Public listing access is verified; source remains disabled, adapter-free and not configured.

## Duplicate/conflict check

Checked current main SHA `0b893a7c7bf8ed6d028d87a9f4d38c3670a415fe` before editing:

- No `izmir_ism_direct_purchase` key in `backend/app/collector/registry.py`.
- No matching source in `backend/app/collector/source_catalog.py`.
- No `izmir_ism` institution row in `backend/data/procurement_target_inventory.csv`.
- Existing `izmir_esrefpasa` is a different municipal hospital / municipality entry and is not reused as this provincial-directorate source.

## KPI treatment

- Registry: +1 official source record.
- Official source catalogue: +1.
- Public access: verified from the official embedded listing.
- Target inventory: +1 institution row, counted separately from sources.
- Adapter/configured/production scan: none.
- No recall or dedup benchmark change.
