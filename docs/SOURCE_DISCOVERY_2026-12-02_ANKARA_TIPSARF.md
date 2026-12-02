# Ankara Üniversitesi Tıp Fakültesi Hastaneleri — official purchase listing evidence (2026-12-02)

## Official endpoint

- Listing: https://tipsarf.medicine.ankara.edu.tr/home/directsupply
- Existing registry key: `ankara_tipsarf_procurement`
- New target row: `ankara_tipsarf_hospital`
- Institution: Ankara Üniversitesi Sağlık Uygulama ve Araştırma Hastanesi

The official hospital listing was directly opened on 2026-12-02. Its menu exposes Doğrudan Temin, İhaleler, Tamamlanmış İlanlar and İptal edilen İlanlar.

## Directly observed listing behavior

- Page 1 and page 2 were opened directly.
- Pagination exposes pages 1–4, with ten notices visible on each inspected page.
- Page 1 includes dated entries such as 195477 (PHİLİPS MARKA SKOPİ CİHAZI TEKERLEĞİ ONARIMI; 2026-12-03 12:00) and 195471 (3 KALEM TIBBİ MALZEME ALIMI — KARDİYOLOJİ; 2026-12-02 12:00).
- Page 2 returns a distinct set of dated entries, including 195413 (2 KALEM SARF LABORATUVAR MALZEME ALIMI; 2026-12-04 13:00).
- A detail page exposes PDF and specification attachment links. In this review, structured detail fields were rendered as placeholders by the public HTML extraction.

The inspected sample confirms a current, paginated institutional purchasing listing. It does not establish an ophthalmology-specific current notice; the sample items are general hospital/medical purchases.

## Implementation boundary

- Registry: existing `ankara_tipsarf_procurement` key reused; public listing was already marked verified.
- Source catalogue: one missing official catalogue entry added.
- Target inventory: one institution row added because the hospital was not previously represented.
- Adapter: none.
- Runtime configured: no.
- Production scan: none.
- Pagination page 1/2 is confirmed; full page 3/4 traversal, stable recurring-feed behavior, detail-field extraction and attachment parsing remain unverified.

## Duplicate/conflict check

- Existing registry key found and reused; no duplicate source key created.
- No existing `ankara_tipsarf_hospital` target ID was present.
- No source-catalogue entry for `ankara_tipsarf_procurement` was present.
- No matching open PR or branch was found before creating this change.
- No adapter or production configuration was changed.

## KPI treatment

- Registry records: unchanged.
- Public-access verified: unchanged; the registry record was already verified.
- Official source catalogue: +1.
- Adapter/configured/production scan: unchanged.
- Target inventory: +1 source-catalogued institution.
- Recall and dedup benchmarks: unchanged; no new ratio is inferred.
