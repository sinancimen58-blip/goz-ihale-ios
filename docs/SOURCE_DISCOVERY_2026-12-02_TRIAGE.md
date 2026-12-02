# Source discovery triage — 2026-12-02

This note records candidate dispositions from the 2 December 2026 source-discovery pass. It is intentionally a discovery/duplicate-control document: no source registry, adapter, allowlist, or target-inventory counts are changed by this note.

## Adıyaman Eğitim ve Araştırma Hastanesi — existing source; do not duplicate

- Official purchasing index: https://adiyamaneah.saglik.gov.tr/TR-1028420/satinalma--ihale-duyurulari.html
- Current dated notice (published 25 November 2026; final offer date 30 November 2026): https://adiyamaneah.saglik.gov.tr/TR-1636724/dogrudan-temin-ilanlari-son-teklif-tarihi-30112026-son-teklif-mektubu-saati-12.html
- The index exposes pagination (pages 1–5) and multiple dated direct-procurement notices.
- Already represented by registry key `adiyaman_eah_purchase`, with public access verified and target-inventory row `adiyaman_eah`.
- Disposition: duplicate of an existing verified source. Do not add a second source key. Item-level ophthalmology relevance, adapter coverage and production scans remain separate unverified dimensions.

## Bursa Şehir Hastanesi — existing catalog candidate; no second key

- Official direct-procurement page: https://bursasehir.saglik.gov.tr/TR-482743/dogrudan-temin-ilanlari.html
- The official page and navigation identify the Purchasing Unit, Direct Procurement Notices and 22/F patient-based bulk purchases. The fetched page body shows only the 24 April 2026 page date and no current item list in this pass.
- Already represented by registry key `bursa_city_hospital_purchase` and a target-inventory row. Its registry public-access status remains `not_verified`.
- Disposition: do not create a duplicate. Revisit only after a current notice listing or the separate 22/F feed can be directly fetched and its continuity established.

## Çubuk Halil Şıvgın Devlet Hastanesi — stale listing; not admitted

- Official site tree: https://cubukdh.saglik.gov.tr/siteagaci
- Linked Direct Procurement Notices page: https://cubukdh.saglik.gov.tr/TR-584865/dogrudan-temin-ilanlari.html
- The site tree exposes Direct Procurement, 22/F, Approximate Cost and Tender Notices, but the linked direct-procurement page itself is dated 19 April 2022 and displays only two old items (0267 and 0270).
- Disposition: not a current 2026 listing endpoint. Do not add as a source or target solely on the basis of the navigation menu. Recheck only if a current, dated listing URL is found.

## Bingöl İl Sağlık Müdürlüğü — EKAP referral, not an independent source

- Official page: https://bingolism.saglik.gov.tr/TR-398224/ihale-ve-satin-alma.html
- The page states that provincial health-institution tenders and direct-procurement notices are accessed through EKAP and links to EKAP tender and direct-procurement search.
- Disposition: no separate public listing endpoint identified. Do not count the page as an independent source alongside EKAP; retain it as evidence of the institution's EKAP discovery route.

## Battalgazi Devlet Hastanesi — search-indexed notices, direct page unavailable

- Official site tree: https://battalgazidh.saglik.gov.tr/siteagaci
- Search-indexed direct-procurement notice: https://battalgazidh.saglik.gov.tr/TR-1567921/emine-guler-hastabasi-malzeme-alimi.html
- Search indexing exposes a July 2026 notice and other purchasing items, but opening the specific notice on 2 December 2026 returned the site's “page not found” response. A stable parent listing endpoint with current, directly retrievable entries was not confirmed.
- Disposition: discovery lead only. Do not mark public access verified, add an adapter, enable it, or claim a scan. Revisit when a stable official listing URL can be opened.

## Aydın Adnan Menderes Üniversitesi Hastanesi — procurement unit confirmed; public listing not found

- Official hospital administrative workflow page: https://hastane.adu.edu.tr/tr/idari-birimler-is-akis-semalari-185
- Official direct-procurement workflow PDF: https://hastane.adu.edu.tr/upload/dosyalar/menu-dosya-20250120-153664-238.pdf
- These documents confirm a hospital revolving-fund direct-procurement unit and its duties, but they are process documents, not a public notice listing endpoint.
- Third-party procurement listings surfaced recent hospital direct-purchase notices, but they do not establish an official ADÜ public feed.
- Disposition: no source registry entry until an official, public listing endpoint is identified and directly verified.

## Result and implementation gate

- No new independent official purchasing endpoint met the bar for source-registry admission in this pass.
- No new source key, adapter, configured key, scan-ledger row, or target-inventory institution is claimed.
- A page-tree menu, workflow PDF, search-engine result, third-party aggregator record, or referral to EKAP is not sufficient by itself to claim a new public procurement feed.
- For any future candidate, first verify the official URL directly, current dated entries, pagination or document links, repeatable access, and whether the endpoint is distinct from an existing registry key. Implement an adapter only after the endpoint behavior is verified.
