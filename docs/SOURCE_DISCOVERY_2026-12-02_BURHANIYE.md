# Burhaniye State Hospital — official open-tender source discovery (2 December 2026)

## Source and scope

- Institution: Burhaniye Devlet Hastanesi, Balıkesir İl Sağlık Müdürlüğü
- New source key: `burhaniye_state_hospital_open_tenders`
- Official open-tender listing: https://burhaniyedh.saglik.gov.tr/TR-1292487/acik-ihaleler.html
- Existing target row: `burhaniye_state_hospital`
- Public listing access: verified by direct page review on 2026-12-02
- Adapter: none
- Runtime configured: no
- Production scan: none

## Directly reviewed official evidence

1. The hospital homepage exposes a dedicated `Satın Alma > Açık İhaleler` link to the open-tender listing.
2. The open-tender page was directly opened on 2026-12-02. Its visible page date is 16 September 2026 and it exposes dated tender records plus a completed-tenders archive link.
3. The homepage links a current notice dated 24 November 2026: “26 Kalem Tıbbi Sarf Malzeme Alımı Yapılacaktır”, İKN 2026/2094083. The official notice states a tender date of 15 December 2026 at 11:00 and identifies Burhaniye State Hospital as the purchasing authority.
4. The separate direct-purchase page says that all purchases under 4734 Article 22/d and 22/f are published through EKAP and provides the authority filters for Burhaniye. It is not an independent direct-purchase feed.

## Duplicate and target reconciliation

- No `burhaniye_state_hospital_open_tenders` key existed in the source registry.
- No matching key existed in the official source catalogue.
- The institution already existed once in target inventory as `burhaniye_state_hospital` with `target_only` status.
- This change reuses that row and changes it to `source_catalogued`; it does not add a second institution.
- The new source covers the hospital's public open-tender listing only. EKAP remains the publication route for its 22/d and 22/f direct purchases.

## Validation boundary

The official listing and a current public tender notice are accessible. Repeatable pagination/feed continuity, attachment extraction and ophthalmology-specific relevance have not been independently tested. Therefore the source remains catalogue-only, disabled, adapter-free and absent from the runtime allowlist. No production scan or new notice ingestion is claimed.

## Evidence URLs

- Homepage: https://burhaniyedh.saglik.gov.tr/
- Open tenders: https://burhaniyedh.saglik.gov.tr/TR-1292487/acik-ihaleler.html
- Current tender notice (2026/2094083): https://burhaniyedh.saglik.gov.tr/TR-1636428/26-kalem-tibbi-sarf-malzeme-alimi-yapilacaktir-ihale-kayit-no-20262094083.html
- Direct-purchase/EKAP instructions: https://burhaniyedh.saglik.gov.tr/TR-1292488/dogrudan-temin.html
