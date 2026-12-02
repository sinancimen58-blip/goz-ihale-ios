# Source discovery: İzmir Kâtip Çelebi Üniversitesi

**Review date:** 2026-12-02  
**Source key:** `ikcu_university_purchase`  
**Target ID:** `ikcu_university`  
**Status:** official public listing verified; catalog-only

## Official endpoint

- Listing: https://imidb.ikcu.edu.tr/S/21847/satin-alma-ilanlari
- Institution unit: İzmir Kâtip Çelebi Üniversitesi, İdari ve Mali İşler Daire Başkanlığı
- The public table exposes date/deadline, procurement title, quantity, request/tender number, procurement procedure, status and links to technical specifications and offer-request letters.

## Directly reviewed records

- **2026/122 — Biomedical Engineering laboratory consumables:** four items; direct procurement. The official offer-request letter is dated 2026-11-25 and states a submission deadline of **2026-12-01 17:30**. This deadline had passed at review time, so this is historical source evidence, not an open opportunity.
- The linked technical specification and offer-request PDF were both opened directly:
  - Technical specification: https://imidb.ikcu.edu.tr/Share/454AF996AC29DEE81B8DF1E1739C92A0
  - Offer-request letter: https://imidb.ikcu.edu.tr/Share/9D58EB2D2E3B06E327F6D68699D712C6
- The specification describes shoe covers and nitrile gloves for the Biomedical Engineering laboratory. **No ophthalmology-specific purchase was confirmed in the sampled records.**
- The page also lists a 2026/93 fixture purchase with a 2026-12-03 date; it is not a medical/ophthalmology purchase.

## Duplicate and target reconciliation

- Exact source key `ikcu_university_purchase` and exact listing URL were absent from the current main and PR source catalogue, registry and procurement target CSV before this change.
- `institution_targets.py` already contains İzmir Kâtip Çelebi University Hospitals as a search target; that is a search-plan entry, not a source endpoint. The canonical procurement target CSV did not contain a university-level IKCU purchasing record, so `ikcu_university` is added there once.
- This is the university's central purchasing announcements page, not a claim that the hospital has a separate procurement portal.

## Implementation boundary

- Added to the official source catalogue and registry as `public_access_status="verified"`.
- Disabled by default; `adapter_kind="none"`.
- No runtime allowlist/configuration change.
- No production scan or adapter implementation.
- Before adapter work, validate pagination/postback behavior, repeated-feed continuity, stable notice identifiers, attachment extraction and terms of use.
- Reconcile mirrored notices against EKAP using issuer plus request/tender number; do not count mirrored notices as separate purchases.

## Evidence

- Official listing: https://imidb.ikcu.edu.tr/S/21847/satin-alma-ilanlari
- Direct official document links above.
