# Gaziantep Dr. Ersin Arslan Eğitim ve Araştırma Hastanesi — source discovery

**Review date:** 2026-12-01  
**Classification:** official public purchasing listing verified; adapter/configuration/production scan not implemented.

## Evidence

- [Official hospital purchase list](https://drersinarslaneah.saglik.gov.tr/TR-632421/satin-alma.html) opens publicly and displays dated purchasing entries.
- The page contains ophthalmology-relevant entries, including **25319 — ophthalmic MVR blade**, **25185 — ophthalmic solution**, and **25177 — hydrophobic acrylic intraocular lens**.
- Visible offer instructions and dated entries are evidence of a public listing; this review does not claim that every historical document, pagination path or downstream PDF is retrievable.

## Registry decision

Add the official listing as a verified public source, but leave it disabled and adapter-free until repeatable endpoint behavior is tested.

- Registry key: `dr_ersin_arslan_eah_purchase`
- Target inventory: `dr_ersin_arslan_eah` / `source_catalogued`
- Public listing verified: yes
- Adapter: none
- Configured allowlist: no
- Production scan: no

## Validation gate

Use Playwright/Python for repeatability, pagination and document-link inspection. Do not implement or enable an adapter until the listing behavior is repeatable. No supplier authentication or offer submission flow is assumed or bypassed.

Evidence URL:
- https://drersinarslaneah.saglik.gov.tr/TR-632421/satin-alma.html
