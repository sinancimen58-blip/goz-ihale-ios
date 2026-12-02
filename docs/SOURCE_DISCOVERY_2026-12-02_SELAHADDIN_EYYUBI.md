# Selahaddin Eyyubi Devlet Hastanesi — official procurement listing evidence (2026-12-02)

## Official listing endpoint

- Hospital: Selahaddin Eyyubi Devlet Hastanesi, Diyarbakır
- Archive: https://diyarbakirdh.saglik.gov.tr/TR-115763/ihale-duyurulari.html
- Site tree: https://diyarbakirdh.saglik.gov.tr/siteagaci
- Registry key: `selahaddin_eyyubi_hospital_purchase`
- Target row: `selahaddin_eyyubi_dh`

The official site tree links a dedicated “İhale Duyuruları” archive. The archive was directly opened on 2026-12-02; pages 1, 2 and 3 were opened separately. The archive currently displays a 2026-09-28 date and dated medical/biomedical purchasing notices. The hospital homepage separately exposes newer, dated purchase announcements, including the notice below.

## Current ophthalmology-adjacent notice

Official notice:
https://diyarbakirdh.saglik.gov.tr/TR-1639987/4-kalem-avadanlik-yedek-parcaanestezi-cihazi-oftalmoskop-cihazi-ventilator-cihazinda-kullanilacak-alim-isiteklif.html

Official attachment:
https://dosyahastane.saglik.gov.tr/Eklenti/640949/0/4-kalem-avadanlik-yedek-parcaanestezi-cihazi-oftalmoskop-cihazi-ventilator-cihazinda-kullanilacak-alim-isiteklifpdf.pdf

- Notice date: 2026-11-30.
- Procurement method: 4734 sayılı Kanun 22/d direct procurement.
- Offer deadline: 2026-12-02 at 14:00.
- The first page of the official eight-page PDF confirms four spare-part lines:
  1. Anaesthesia device ventilation-control card.
  2. Positive-pressure ventilation control valve.
  3. Eight rechargeable ophthalmoscope batteries (6 × 1.5 V and 2 × 3.75 V).
  4. Ventilator main board.

This is a genuine ophthalmology-adjacent spare-parts item, not a claim of a complete ophthalmic device purchase. The source is the hospital's general procurement notice archive.

## Directly observed endpoint behavior

- The dedicated archive page opened directly.
- Archive pages 1, 2 and 3 were opened; pagination uses the `Sayfa` query parameter.
- The official homepage's current announcement block linked the 2026-11-30 ophthalmoscope-spares notice.
- The notice detail page opened and exposed a PDF attachment.
- The official PDF has eight pages; page 1 was visually inspected and confirms the line items and deadline.

Archive freshness/recurring-feed continuity and full extraction of all PDF pages remain unverified. No adapter is justified yet.

## Duplicate/conflict check

Checked main SHA `c92f43a07e498154af01d205a4c921f4895037d5` before editing:

- No registry key `selahaddin_eyyubi_hospital_purchase` existed.
- No source-catalogue key `selahaddin_eyyubi_hospital_purchase` existed.
- No target row `selahaddin_eyyubi_dh` existed.
- The existing `bb_diyarbakir` row is Diyarbakır Metropolitan Municipality and is a different target; it was not reused as the hospital.
- No open PR or same-purpose branch existed.
- One source record and one matching hospital target row are added; no municipality target is changed.

## Implementation boundary

- Registry: +1 official source, public listing verified.
- Official source catalogue: +1.
- Target inventory: +1 source-catalogued hospital.
- Adapter: none.
- Runtime configured: no.
- Production scan: none.
- No production allowlist or data changes.

## KPI treatment

- Registry records: +1.
- Public-access verified: +1.
- Official source-catalogue entries: +1.
- Adapter/configured/production scan: unchanged.
- Recall and dedup benchmarks: unchanged; no new ratios inferred.
