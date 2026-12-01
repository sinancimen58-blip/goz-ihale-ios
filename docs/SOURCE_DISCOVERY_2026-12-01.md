# Source discovery — 1 December 2026

## Mersin University Hospital target reconciliation

- Existing source key: `mersin_university_hospital_purchase`; the registry entry was already present, so no duplicate source was created.
- Existing official hospital homepage: https://hastane.mersin.edu.tr/tr/ . The prior public procurement/cataract sample supports the existing public-access status; the source remains disabled and adapter-free.
- Indexed corporate purchasing listing: https://hastane.mersin.edu.tr/tr/kurumsal-satin-alma-ilanlari/ . Search-indexed content displays dated current purchasing notices. Direct fetch of this listing returned HTTP 502 during this pass (1 December 2026), so the direct listing endpoint is not claimed as independently live-fetched.
- Reconciliation: the existing source was added to target inventory and the official discovery catalog. No new registry source, adapter, runtime configuration, or production scan is claimed.
- Duplicate check: main registry already had the Mersin University Hospital source key; target inventory had no Mersin University Hospital row and source catalog had no corresponding entry.
- Evidence: https://hastane.mersin.edu.tr/tr/ and https://hastane.mersin.edu.tr/tr/kurumsal-satin-alma-ilanlari/ .

## Ankara Bilkent City Hospital — public procurement-list discovery

- Official purchase menu: https://ankarasehir.saglik.gov.tr/TR-408390/satinalma.html . The menu links to direct-purchase (22D), patient-specific 22/F, tender announcements and archive.
- Public direct-purchase listing fetched: https://ankarasehir.saglik.gov.tr/TR-408391/dogrudan-temin-ilanlari.html . The page exposes a dated listing table; entries in the fetched page are dated 27 November 2026 and it states that direct-purchase notices are also published on EKAP.
- Public 22/F listing: https://ankarasehir.saglik.gov.tr/TR-408392/22f-hasta-bazli-alimlar-ilanlari.html . The page states 838 entries and shows dated notices in the current list.
- Public tender listing: https://ankarasehir.saglik.gov.tr/TR-408394/ihale-ilanlari.html . The fetched page lists dated 2026/2027 procurement notices, including medical supplies and equipment.
- Status: official public listings verified; source catalogued, disabled, adapter-free and not production-configured. No ophthalmology-specific relevance is claimed from the reviewed 22D listing in this pass.
- Duplicate check: `ankara_bilkent_city_hospital_purchase` was absent from the main registry and procurement target inventory before this change; no duplicate source key or target row was found.
- Evidence: the official menu and listing pages above were directly opened on 1 December 2026.
