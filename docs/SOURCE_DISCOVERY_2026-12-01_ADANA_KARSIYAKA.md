# Adana Karşıyaka State Hospital — procurement source discovery

**Review date:** 2026-12-01  
**Classification:** Official source candidate; search-index evidence only. Direct repeatable listing extraction and endpoint behavior have not been validated. No adapter or production scan.

## Official evidence

- Official purchasing page: https://adanakarsiyakadh.saglik.gov.tr/TR-1190556/dogrudan-temin-ilanlar.html

The official page was surfaced by web search and its indexed content displayed dated direct-purchase entries, including items with deadlines around 25–30 November 2026. This establishes a candidate official purchasing page, but does not establish stable feed behavior, pagination, or ophthalmology-specific coverage.

## Reconciliation check

- The current main source registry and source catalogue were checked; this source key was not present in the current source catalogue.
- The current university/city hospital target inventory did not include this hospital as a named target.
- Open PRs #63 and #64 already modify the shared source-catalogue and test files. This discovery note deliberately does not modify those shared files or add a source key while those PRs remain open.

## Next validation

1. Open the official page directly and verify the actual listing rows and document links.
2. Confirm repeatable pagination and stable URLs.
3. Confirm ophthalmology-relevant purchasing evidence, if any.
4. Only after endpoint behavior is validated, reconcile a catalog-only source entry and test; do not implement an adapter prematurely.
