# Source discovery — 1 December 2026

## Mersin University Hospital target reconciliation

- Existing source key: `mersin_university_hospital_purchase`; the registry entry was already present, so no duplicate source was created.
- Existing official hospital homepage: https://hastane.mersin.edu.tr/tr/ . The prior public procurement/cataract sample supports the existing public-access status; the source remains disabled and adapter-free.
- Indexed corporate purchasing listing: https://hastane.mersin.edu.tr/tr/kurumsal-satin-alma-ilanlari/ . Search-indexed content displays dated current purchasing notices. Direct fetch of this listing returned HTTP 502 during this pass (1 December 2026), so the direct listing endpoint is not claimed as independently live-fetched.
- Reconciliation: the existing source was added to target inventory and the official discovery catalog. No new registry source, adapter, runtime configuration, or production scan is claimed.
- Duplicate check: main registry already had the Mersin University Hospital source key; target inventory had no Mersin University Hospital row and source catalog had no corresponding entry.
- Evidence: https://hastane.mersin.edu.tr/tr/ and https://hastane.mersin.edu.tr/tr/kurumsal-satin-alma-ilanlari/ .
