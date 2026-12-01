# Çanakkale Onsekiz Mart Üniversitesi Hastanesi — e-Satın Alma source discovery

**Review date:** 2026-12-01  
**Classification:** official portal entry point / catalog-only; not a verified public notice listing

## Evidence

- [Official hospital e-Satın Alma portal](https://onlinehastane.comu.edu.tr/HbysWeb/ESatinAlma/Ihaleler.aspx) is publicly reachable and presents an **Açık Olan İhaleler** section and procurement-category counts, including medical consumables and devices.
- [Detailed search page](https://onlinehastane.comu.edu.tr/HbysWeb/ESatinAlma/DetayliArama.aspx) exposes a public search form for concluded procurement notices with fields for tracking number, date, requesting unit, material name and category.
- The pages identify themselves as the Çanakkale Onsekiz Mart University Hospital e-MIA-MED purchasing system. Search-result and page-shell evidence do not establish that notice rows, pagination or documents are consistently retrievable without supplier authentication.

## Registry decision

Add the existing official hospital portal as a **not_verified / catalog-only** source candidate. This does not claim public-listing verification.

- Registry key: `comu_hospital_purchase`
- Target inventory: `comu_hospital` / `source_catalogued`
- Public listing verified: no
- Adapter: none
- Configured allowlist: no
- Production scan: no

## Validation gate

Use non-paid Playwright/Python inspection to verify publicly accessible notice rows, search-result behavior, pagination and document links. Do not implement an adapter unless a stable, public listing behavior is confirmed. Supplier login and price-submission flows are not assumed accessible and will not be bypassed.

Evidence URLs:
- https://onlinehastane.comu.edu.tr/HbysWeb/ESatinAlma/Ihaleler.aspx
- https://onlinehastane.comu.edu.tr/HbysWeb/ESatinAlma/DetayliArama.aspx
