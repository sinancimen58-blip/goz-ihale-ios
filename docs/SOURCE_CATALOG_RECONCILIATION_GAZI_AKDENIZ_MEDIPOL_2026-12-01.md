# Source catalogue reconciliation — Gazi, Akdeniz and Medipol

**Review date:** 2026-12-01  
**Classification:** Existing public-verified registry sources reconciled into the source catalogue. No adapter, configuration, or production scan implemented.

## Gazi University Hospital

- Official listing: https://ihale.gazi.edu.tr/Public/Index
- Registry evidence: public hospital purchasing list includes ophthalmology/biomedical notices.
- Important limitation: the page states online information is for vendor information and not an official legal notice; verify details with the purchasing unit.
- Registry key: `gazi_hospital_purchase`
- Adapter/configuration/production scan: none.

The historical Gazi coverage sample remains **0/8 capture recall and 0/8 end-to-end recall** (8 false negatives). This is a source-specific reviewed sample, not a nationwide estimate.

## Akdeniz University Hospital

- Official e-MIA-MED listing: https://hastanelab.akdeniz.edu.tr/HbysWeb/ESatinalma/Ihaleler.aspx
- Public index and detail-search pages were fetched 2026-11-30; a public 2024 ophthalmology purchase-detail page lists 19 ophthalmic items.
- Registry key: `akdeniz_hospital_procurement`
- Adapter/configuration/production scan: none.

## İstanbul Medipol University

- Official listing: https://www.medipol.edu.tr/universite/ihaleler
- Public tender listing fetched 2026-11-30; dated current notices visible. Archived ophthalmic device acquisitions confirm domain relevance.
- Registry key: `medipol_university_procurement`
- Adapter/configuration/production scan: none.

## Reconciliation

The Gazi target row is added because it was absent from the target inventory. Akdeniz and Medipol rows already existed and are checked by regression tests. These institution rows are not counted as sources; the registry and source catalogue entries are counted separately.

All three source definitions remain disabled and adapter-free pending independent extraction and source-specific coverage validation.
