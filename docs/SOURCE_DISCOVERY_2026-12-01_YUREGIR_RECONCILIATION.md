# Adana Yüreğir Devlet Hastanesi — source catalogue reconciliation

**Review date:** 2026-12-01  
**Classification:** Official public purchasing listing directly opened and verified. Registry and target already exist on main; this reconciles the missing source catalogue entry only.

## Evidence

- [Official Yüreğir direct-purchase list](https://yuregirdh.saglik.gov.tr/TR-1580608/dogrudan-temin-ilanlar.html)
- The public list includes ophthalmology-relevant purchases, such as Fako cassette/disposable purchases, eye pads and eye drapes.
- This confirms listing visibility, not repeatable pagination or document-link extraction.

## Reconciliation

- Registry key: `yuregir_hospital_purchase`
- Target: `yuregir_hospital` (already source-catalogued/public-listing-verified in main)
- Registry: public verified
- Source catalogue: missing before this change
- Adapter: none
- Configured: no
- Production scan: no

## Validation gate

Catalogue and test only. Validate repeatable extraction with Playwright/Python before adapter implementation.
