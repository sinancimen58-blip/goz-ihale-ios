# Fırat Üniversitesi Hastanesi — procurement source discovery

**Review date:** 2026-12-01  
**Classification:** official procurement entry point; catalog-only / not public-listing verified

## Evidence

- [Official Döner Sermaye İşletme Müdürlüğü home](https://donersermy.firat.edu/index.html) links to the **SATINALMA** section and states that current notices are published through its purchasing information system.
- [Purchasing list](https://donersermy.firat.edu/satinalma.aspx) is the official listing URL. Search-index evidence surfaced a dated **GÖZ HASTALIKLARI KLİNİĞİ - 2 KALEM MALZEME ALIMI** entry (16 October 2026) and other direct-purchase rows. Direct retrieval of the list timed out on this review date.
- [Official historical ophthalmology procurement document](https://donersermy.firat.edu/dosyalar/G%C3%96Z%20HASTALIKLARI%201215%20SONU%C3%87.pdf) confirms that the hospital publishes department-specific purchase documents. This historical PDF is evidence of the source's procurement relevance, not a claim about current notice freshness.

## Registry and inventory decision

The source key `firat_hospital_purchase` already exists in the source registry; this review did **not** create a duplicate registry entry. It adds the existing key to the expanded source catalogue and target inventory.

- Registry public access status: **not_verified**
- Target inventory: **source_catalogued**
- Adapter: none
- Configured allowlist: no
- Production scan: no
- Listing pagination, item detail and document link behavior: not verified

## Validation gate

Use non-paid Playwright/Python inspection or a public fetch from the repository/VPS runner to verify list rows, pagination, document links and stable URL behavior. Only then consider public-listing verification and an adapter. Do not scrape private/authenticated pages or treat search-index evidence as live collection.
