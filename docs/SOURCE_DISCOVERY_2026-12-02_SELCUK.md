# Selçuk Üniversitesi Tıp Fakültesi Hastanesi — tender-index evidence (2026-12-02)

## Decision

Reconcile the already-existing registry key `selcuk_university_hospital_purchase` into the official source catalogue. Do not create a second registry record or target-inventory institution.

Keep the source disabled/catalog-only. The current tender list and detail pages are indexed on the hospital's official domain, but direct page fetch was inaccessible during this review. Keep `public_access_status=not_verified`; do not implement an adapter or add runtime configuration.

## Official evidence

1. Hospital tender listing: https://hastane.selcuk.edu.tr/ihaleler
2. Current tender detail: https://hastane.selcuk.edu.tr/ihale-detay/1152
3. Official indexed detail for the current tender: https://hastane.selcuk.edu.tr/ihale-detay/1152
4. Official indexed historic eye-clinic procurement document: https://hastane.selcuk.edu.tr/index.php/contact-us/panel/uploads/ihaleler/2026-09-28_09-46-17_106183-%20B.rtf

Official-domain search evidence reviewed 2026-12-02:

- The listing reports one active tender: `107836-26/1201`, “AMELİYATHANE İÇİN 3 KALEM MALZEME ALIMI”.
- Publication shown as 2026-11-30 11:54.
- Application deadline: 2026-12-03 16:00.
- Tender time: 2026-12-03 16:30.
- The tender detail exposes an RTF document (`107836.rtf`, approximately 387.7 KB) and says that detailed information is in the document.
- A separate indexed 2026-11-19 listing shows “GÖZ HASTALIKLARI POLİKLİNİĞİ İÇİN 5 KALEM MALZEME ALIMI”, reference `107616-26/1163`.

The current 3-item operating-room purchase is not being labelled ophthalmology-specific. The historical eye-clinic purchase establishes item-level ophthalmology relevance for this institution, but its detailed RTF contents were not independently parsed in this review.

## Access and implementation status

- Official-domain indexed listing/detail evidence: present.
- Direct page fetch from this review environment: inaccessible.
- Registry public-access status: `not_verified`.
- Source catalogue: catalog-only entry added.
- Target inventory: existing `selcuk_university_hospital` row reused and evidence date refreshed.
- Adapter: none.
- Runtime configured: no.
- Production scan: none.
- Pagination, attachment download/extraction and recurring-feed continuity: not verified.

## Duplicate/conflict check

Checked current main SHA `805ea8b1751f31ecd0ceb5bf19041f6206fbf837` before editing:

- Registry already contains exactly one `selcuk_university_hospital_purchase` key.
- Target inventory already contains exactly one `selcuk_university_hospital` row.
- Source catalogue did not contain the key.
- No second registry key or target row was created.

## KPI treatment

- Registry records: unchanged.
- Public-access verified: unchanged; this remains search-index evidence, not direct-fetch verification.
- Official source-catalogue entries: +1.
- Adapter/configured/production scan: unchanged.
- Target inventory: unchanged.
- Recall and dedup benchmarks: unchanged; no new ratios are inferred.
