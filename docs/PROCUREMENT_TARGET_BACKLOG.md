# Procurement source discovery target backlog (30 November 2026)

This is a **target-institution backlog**, not a source registry. Target-only institutions do not increase the discovered-source KPI until a real purchasing channel has been located and verified. The inventory currently contains 30 metropolitan municipality targets, 8 private hospital/eye-care targets, 7 public/city-hospital source targets and 2 university-hospital targets.

- `registry_status=target_only`: no stable, independently verified purchasing portal is recorded for this target.
- `candidate_url`: a lead only, not a public-access claim. Review the URL and record evidence before promotion to the source registry.
- `url_status`: `not_located`, `timeout`, `single_notice_only`, or `supplier_registration_only` describes current discovery evidence and is not adapter status. A supplier registration form alone is not a notice listing/feed.
- Search the target's official purchasing/contracting page and cross-check EKAP where applicable. Do not infer endpoints from general homepages or enable adapters without a listing-page probe.
- Keep target counts separate from source-portal KPIs and production scan ledger.

Inventory includes 30 metropolitan municipality health/medical purchasing targets, 8 private hospital/independent eye-care targets, 7 public/city-hospital targets and 2 university-hospital targets (Medipol and Akdeniz). Four municipality targets (Ankara, Kahramanmaraş, Bursa and Mersin), all seven public/city-hospital targets and both university-hospital targets are `source_catalogued` with registry keys and public-listing evidence. This does not imply adapter or production scan coverage. The remaining 26 municipality targets and all eight private/independent targets are still target-only. Total inventory: 47 targets; 13 source-catalogued and 34 target-only.


## Reconciliation rules

- Add `registry_key` when a target is promoted to `source_catalogued`; it must match a source key in `backend/app/collector/registry.py`.
- `candidate_url` must match the canonical URL in that registry entry. This link is a reconciliation check, not an adapter or scan claim.
- The coverage KPI report now shows total targets, promoted targets, target-only targets and reference mismatches separately from source KPIs.


## Medicana supplier-registration lead — 30 November 2026

The official supplier-registration form at https://www.medicana.com.tr/sizi-dinliyoruz/tedarikcimiz-olun is public and includes biomedical categories (medical devices, spare parts, maintenance/repair) and a “Göz” medical-material category. It is recorded as `supplier_registration_only` in the target backlog, not as a procurement source: no public recurring tender/notice feed was verified. The Medicana target remains `target_only`; this does not change the source registry or public-source KPIs.

## Medipol and Akdeniz public purchasing discovery — 30 November 2026

- Medipol: https://www.medipol.edu.tr/universite/ihaleler — official public tender index with dated listings. Historical ophthalmology-device tender evidence includes the 2024 OCT angiography combined-device notice and 2023 eye ultrasound, corneal topography and biometry notice. Public listing verified; adapter/production scan not implemented.
- Akdeniz University Hospital: https://hastanelab.akdeniz.edu.tr/HbysWeb/ESatinalma/Ihaleler.aspx — official e-MIA-MED public tender index. The DetayliArama page and a publicly accessible 2024 ophthalmology purchase detail (19 items) were verified. Public listing verified; adapter/production scan not implemented.
