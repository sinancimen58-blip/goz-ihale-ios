# Fethiye and ÇOSB Kapaklı hospital purchasing discovery (2026-12-02)

## Decisions

Two official hospital candidates were checked, with deliberately different classifications:

1. **ÇOSB Kapaklı Devlet Hastanesi** — add one disabled, catalog-only registry/source-catalogue entry. The official page is accessible, but this review found only a concluded canteen/cafeteria lease notice, not a current recurring medical/direct-purchase listing. Keep `public_access_status=not_verified`; no adapter, runtime configuration or production scan.
2. **Fethiye Devlet Hastanesi** — add only a target-inventory row with `target_only`. The official purchasing notice points to a Satınalma Birimi information page, not a dated public listing endpoint. Do not create a source registry record or count this institution as a source.

## Official evidence — Kapaklı

- Site tree: https://kapaklidh.saglik.gov.tr/siteagaci
- Direct Temin and Tenders page: https://kapaklidh.saglik.gov.tr/TR-481452/dogrudan-temin-ve-ihaleler.html

The site tree identifies the hospital, a Satın Alma Birimi, and a Göz Hastalıkları clinic. The linked procurement page is publicly accessible and dated 2026-05-06, but its only exposed notice in this review is “ÇOSB Kapaklı Devlet Hastanesi Kantin ve Kafeterya Kiralama”, with a 2026-03-10 tender date and a concluded status. No current medical/direct-purchase notice or recurring listing behavior was established.

## Official evidence — Fethiye

- Site tree: https://fethiyedh.saglik.gov.tr/siteagaci
- Direct-purchase/approximate-cost information notice: https://fethiyedh.saglik.gov.tr/TR-1270237/hastanemiz-dogrudan-temin-ve-yaklasik-maliyet-ihaleleri-hakkinda.html
- Linked purchasing-unit information page: https://fethiyedh.saglik.gov.tr/TR-1242450/satinalma-birimi.html

The official notice dated 2025-03-24 says that direct-purchase and approximate-cost tender information is followed through the website's “satınalma” area or the linked page. The linked page is a Satınalma Birimi contact/information page, not a dated tender listing. The site tree also lists a Göz Hastalıkları clinic. This is an institution target, not a verified public procurement source.

## Duplicate/conflict check

Main SHA checked before branch creation: `c956a778b228cc2ebe03dcd9b0b280c8126609c2`.

- No Fethiye registry key, source-catalogue key or target row existed.
- No Kapaklı registry key, source-catalogue key or target row existed.
- Kapaklı gets one source registry/catalogue entry and one matching target row.
- Fethiye gets one target-only row only; no source record is created.
- No adapter, configured source or production scan is added.

## KPI treatment

- Registry: +1 (Kapaklı candidate only).
- Official source catalogue: +1.
- Public-access verified: unchanged.
- Adapter/configured/production success: unchanged.
- Target inventory: +2 institutions; one source-catalogued, one target-only.
- Recall/dedup benchmark: unchanged; no ratio inferred.
