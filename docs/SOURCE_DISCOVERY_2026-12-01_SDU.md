# Official procurement source discovery — 1 December 2026

## Süleyman Demirel Üniversitesi Research and Application Hospital procurement portal

- Official portal: https://ihale.sdu.edu.tr/Ilanlar (redirects from the portal root to the listing page).
- The listing search result surfaced 11 entries, including several **SDÜ Araştırma ve Uygulama Hastanesi** unit records titled **BİYOMEDİKAL** and dated 31 August 2026, alongside direct-purchase and open-tender rows.
- Direct page access exposes the official search/filter/table shell; the rendered record data is dynamic. The endpoint and pagination/data-fetch behavior have not yet been independently validated.
- Classification: catalog-only; public listing not yet marked verified in the registry. Adapter, runtime configuration, production scan and ophthalmology-specific notice relevance are not claimed.
- Duplicate check: `sdu_hospital_purchase` was absent from main registry and source catalog; `sdu_hospital` was absent from the target inventory; no open PR covered this source at discovery time.
- Evidence: official portal https://ihale.sdu.edu.tr/Ilanlar and public discovery result showing Hospital-unit BİYOMEDİKAL rows (reviewed 1 December 2026).

## Next validation

Inspect the portal's browser/network behavior using a non-paid local Playwright/Python probe, determine whether a stable public JSON/HTML endpoint exists, and only then consider adapter implementation. No scraping adapter was added in this discovery pass.
