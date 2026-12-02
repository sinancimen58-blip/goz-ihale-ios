# Batman İluh State Hospital — source discovery (2026-12-02)

## Decision

Add `batman_iluh_dh_purchase` as an official, publicly accessible direct-purchase listing. Keep it catalog-only: no adapter, runtime allowlist entry, or production scan is claimed.

## Official evidence

- Hospital site tree: https://batmaniluhdh.saglik.gov.tr/siteagaci
  - The official site tree identifies Batman İluh Devlet Hastanesi.
  - It lists an Eye Diseases clinic and a separate Purchasing section with Direct Purchase, Open Tenders, and Market Research links.
- Direct-purchase listing: https://batmaniluhdh.saglik.gov.tr/TR-8412/dogrudan-temin.html
  - Directly opened on 2026-12-02.
  - The page is dated 2026-12-01 and exposes dated PDF notice links.
  - “3 Kalem Tıbbi Sarf Malzeme Alımı” — offer deadline 2026-12-02 12:00.
  - “6 Kalem Tıbbi Cihaz Bakım Onarım Hizmeti Alımı (12 Aylık)” — offer deadline 2026-12-07 12:00.
- Sample PDFs:
  - https://dosyahastane.saglik.gov.tr/Eklenti/639933/0/3-kalem-tibbi-sarf-malzeme-alimipdf.pdf
  - https://dosyahastane.saglik.gov.tr/Eklenti/639064/0/6-kalem-tibbi-cihaz-bakim-onarim-hizmeti-alimi--12-aylik-pdf.pdf

## Scope and limitations

- The hospital's official site tree lists an Eye Diseases clinic, but the two sampled purchase notices are generic medical supplies/device maintenance. Do not label them ophthalmology-specific.
- The open-tender page currently exposes an old 2017 date; this discovery therefore uses the current Direct Purchase listing, not the stale Open Tenders page.
- The Market Research page displays a 2024 date and is not treated as a current feed.
- Public listing access is verified. Pagination and stable feed continuity have not yet been tested across multiple snapshots.
- PDF links are public and directly linked from the official listing; complete PDF field extraction and notice-level ophthalmology relevance remain unverified.
- No adapter, enabled flag, runtime configuration, production scan, or target-inventory-as-source counting is introduced.

## Duplicate check

Checked the main registry, official source catalogue, and `procurement_target_inventory.csv` on main commit `379c7bf02175ccfd226f51dc81654e8f46cc4937` before editing. No `batman_iluh_dh_purchase`, `batman_iluh_dh`, or Batman İluh source/target record existed.

## KPI treatment

- Registry: one new official source record.
- Public access: verified official listing page.
- Adapter/configured/production scan: none.
- Target inventory: one institution target row, kept separate from source counts.
