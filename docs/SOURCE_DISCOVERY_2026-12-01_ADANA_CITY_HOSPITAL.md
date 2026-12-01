# Adana Şehir Hastanesi — official source discovery

**Review date:** 2026-12-01  
**Classification:** official search-index evidence; direct page fetch timed out; catalog-only; adapter/configuration/production scan not implemented.

## Evidence

- [Official hospital purchasing page](https://adanasehir.saglik.gov.tr/TR%2C46187/satinalma.html)
- The official page was indexed with a current entry titled **2 Kalem Göz Malzemesi Alımı**.
- Direct fetch of the official page timed out during this review. The item is therefore evidence for discovery, not a claim that the page or notice documents were directly fetched and verified.

## Registry decision

Catalog the official hospital endpoint as a candidate, but keep it disabled and adapter-free until repeatable listing extraction is verified.

- Registry key: `adana_city_hospital_purchase`
- Target inventory: `adana_city_hospital` / `source_catalogued`
- Public listing verified: no (`not_verified`)
- Adapter: none
- Configured allowlist: no
- Production scan: no

## Validation gate

Repeat direct fetch, pagination and document-link extraction with Playwright/Python before implementing an adapter. No authentication or offer-submission flow is assumed or bypassed.
