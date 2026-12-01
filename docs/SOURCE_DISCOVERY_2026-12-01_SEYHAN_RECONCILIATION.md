# Seyhan Devlet Hastanesi — source catalogue reconciliation

**Review date:** 2026-12-01  
**Classification:** Official purchasing listing directly opened and verified. Registry and target inventory already exist on main; this change reconciles the missing source-catalog entry only.

## Evidence

- [Official Seyhan State Hospital direct-purchase list](https://seyhandh.saglik.gov.tr/TR-345048/dogrudan-temin--satin-alma.html)
- The page opens publicly and shows a dated ophthalmology-related purchase list. Examples include a **Göz Cerrahi Seti** approximate-cost listing (22 June 2026), and entries for eye-ultrasound equipment parts and optical repair.
- This confirms public listing access and ophthalmology relevance, but not repeatable pagination/document extraction.

## Reconciliation

- Registry key: `seyhan_state_hospital_purchase`
- Target: `seyhan_state_hospital` (already source-catalogued and public_listing_verified in main)
- Registry: already public-verified
- Source catalogue: missing before this change
- Adapter: none
- Configured allowlist: no
- Production scan: no

## Validation gate

This PR adds the source-catalogue record and test/documentation only. No adapter, configuration, or scan behavior is added. Validate listing extraction with Playwright/Python before implementation.
