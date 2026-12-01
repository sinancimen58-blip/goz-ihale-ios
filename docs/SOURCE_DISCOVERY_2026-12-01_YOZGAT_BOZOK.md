# Yozgat Bozok Üniversitesi Hastanesi — source catalogue reconciliation

**Review date:** 2026-12-01  
**Classification:** Official public hospital purchasing source; listing evidence verified; catalogue-only; adapter/configuration/production scan not implemented.

## Evidence

- [Official hospital purchasing homepage](https://hastane.bozok.edu.tr/)
- [Ameliyathane sutur alımı — Göz Servisi, 26 February 2026](https://hastane.bozok.edu.tr/duyuru/ameliyathane-sutur-alimi40359-40360-40351%2Ctr-2691.aspx)
- [Mini Monoka (Göz), 10 July 2026](https://hastane.bozok.edu.tr/haberler/duyuru/mini-monoka-goz--40777%2Ctr-2918.aspx)
- [Göz ameliyat masası alımı, 11 November 2026](https://hastane.bozok.edu.tr/duyuru/goz-ameliyat-masasi-alimi41219-ozel-butce%2Ctr-3136.aspx)
- [Göz ameliyat masası tam hareketli alımı, 24 November 2026](https://hastane.bozok.edu.tr/duyuru/goz-ameliyat-masasi-tam-hareketli-alimi41334-ozel-butce%2Ctr-3162.aspx)

The public pages show dated ophthalmology purchases; the main homepage also exposes a direct-purchase section. This supports source discovery, not a claim that a repeatable listing adapter or production scan has been validated.

## Reconciliation

- Registry key: `bozok_hospital_purchase`
- Target inventory: `bozok_hospital` — already source-catalogued
- Public access: verified in the existing registry
- Adapter: none
- Configured allowlist: no
- Production scan: no

## Validation gate

Keep the source disabled. Verify pagination, listing extraction, and document-link stability with Playwright/Python before implementing an adapter. Do not use authentication or offer-submission flows.
