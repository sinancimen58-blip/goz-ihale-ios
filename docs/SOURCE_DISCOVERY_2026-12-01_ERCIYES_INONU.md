# Source discovery — Erciyes and İnönü (1 December 2026)

## Erciyes University hospital Döner Sermaye purchase list

- Official endpoint: https://erudsim.erciyes.edu.tr/ . The official university procurement-system page links to the hospital Döner Sermaye purchase system.
- The hospital system directly opened on 1 December 2026 and shows dated direct-purchase and tender notices, including medical and consumables purchases.
- Status: public listing verified; catalogued, disabled, adapter-free and not production-configured.
- Ophthalmology-specific relevance is not claimed in this review.
- Duplicate check: no source key or target row for this specific Döner Sermaye listing was found on main; the existing Erciyes purchasing-unit information page remains separate.

## İnönü University Turgut Özal Medical Center

- Official listing: https://www.inonu.edu.tr/ihale
- Official search-index evidence reviewed on 1 December 2026 shows dated Turgut Özal Tıp Merkezi notices, including medical supplies and hospital purchases.
- Direct page fetch timed out in this review. Status therefore remains not_verified / official_index_search_only.
- Catalog-only; no adapter, runtime configuration or production scan is added.
- Duplicate check: no source key or target-inventory row for this listing was found on main.

## Reconciliation

- Add two registry entries, source-catalog entries and distinct target rows with regression tests.
- Erciyes is public-listing verified; İnönü remains search-index-only.
- No adapter, runtime allowlist, collector configuration or production scan is added.

Evidence: Erciyes hospital system https://erudsim.erciyes.edu.tr/ ; official university system https://ihale.erciyes.edu.tr/ ; İnönü official listing https://www.inonu.edu.tr/ihale .