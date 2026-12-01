# Official procurement source discovery — 1 December 2026

## Çınar İlçe Devlet Hastanesi
- Official direct-purchase listing: https://cinardh.saglik.gov.tr/TR-1274644/dogrudan-temin-alimlar.html
- The public page is dated 8 April 2026 and lists dated purchase-document links, including medical consumables.
- Accessibility of the public listing is verified; freshness of the recurring feed and ophthalmology relevance are not. No adapter or production scan is claimed.

## Şarköy Devlet Hastanesi
- Official purchasing page: https://sarkoydh.saglik.gov.tr/TR-1632753/dogrudan-temin.html
- The page was opened and dated 17 November 2026; the notice-body extraction was blank.
- Catalog-only: listing data and endpoint behavior remain unverified; no adapter or production scan.

## Balıkesir İl Sağlık Müdürlüğü
- Official direct-purchase listing: https://balikesirism.saglik.gov.tr/TR-109482/dogrudan-temin.html
- The page displays the direct-purchase listing table and date 30 July 2026; no notice rows were extracted on 1 December 2026.
- Catalog-only: feed continuity, adapter and production scan remain unverified.

## Burhaniye Devlet Hastanesi — target-only
- Official page: https://burhaniyedh.saglik.gov.tr/TR-1292488/dogrudan-temin.html
- The page instructs users to search 22/d and 22/f direct purchases in EKAP with institution filters; no separate recurring public listing endpoint was located.
- Added to target inventory only, without a registry source key or source-count claim.

## Duplicate/overlap check
- Reviewed current main registry, source catalog, target inventory and open PR list at main SHA 497f7c3c3f5bc0c44e070a8794810d288a62794d.
- The three source keys/URLs and four target IDs were absent; no open PR existed at discovery time.
- No adapter, allowlist, production scan, recall or dedup benchmark change is included.

## Next validation
- Verify the public data endpoint and freshness for Şarköy and Balıkesir using non-paid Playwright/Python.
- Recheck the Çınar listing for current feed continuity.
- Implement adapters only after endpoint behavior is independently confirmed.
