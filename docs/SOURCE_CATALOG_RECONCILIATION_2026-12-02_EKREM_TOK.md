# Source catalogue reconciliation — Dr. Ekrem Tok Hospital (2 December 2026)

## Official source

- Institution: Adana Dr. Ekrem Tok Ruh Sağlığı ve Hastalıkları Hastanesi
- Existing registry key: `dr_ekrem_tok_purchase`
- Official listing: https://ekremtokrsh.saglik.gov.tr/TR-402815/dogrudan-temin-ilanlari.html
- Existing target inventory row: `dr_ekrem_tok`
- Public access: already `verified` in the source registry.

## Fresh evidence reviewed

The official direct-purchase page was opened on 2 December 2026. The page is dated 1 December 2026 and exposes a current list of dated medical/equipment and maintenance notices, including offers with deadlines from 2–7 December 2026. The same public archive also contains a historical “Göz Acil Yıkama Kiti” notice with a 26 January 2026 deadline.

This establishes a directly accessible official public listing. It does not establish that the historical eye item is currently open, nor that every listing attachment can be extracted reliably.

## Duplicate and reconciliation check

- The source registry already contains `dr_ekrem_tok_purchase`; no new registry key is added.
- The target inventory already contains the matching `dr_ekrem_tok` institution row; no duplicate target row is added.
- The source catalogue did not contain this key; this change closes only that catalogue gap.
- No adapter, enabled flag, runtime configuration, scan-ledger entry or production scan is added.

## Validation gate

The source remains adapter-free and disabled. Adapter implementation is deferred until repeatable listing/attachment extraction and relevant notice capture are independently validated.

Evidence: https://ekremtokrsh.saglik.gov.tr/TR-402815/dogrudan-temin-ilanlari.html
