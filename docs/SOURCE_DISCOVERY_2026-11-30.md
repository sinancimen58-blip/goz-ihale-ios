# Nationwide procurement source discovery — 30 November 2026

This discovery log records evidence separately from adapter and scan status. It does not claim production scans or source recall.

## Newly catalogued official purchasing channels

| Source key | Institution / source | Evidence | Status |
|---|---|---|---|
| `afsu_hospital_purchase` | Afyonkarahisar Sağlık Bilimleri Üniversitesi Hastane | Public İhale Arşivi and Doğrudan Temin Arşivi: https://hastane.afsu.edu.tr/ihale/ . A public ophthalmology purchase form (trifocal lens) is also archived at https://hastane.afsu.edu.tr/ihale/wp-content/uploads/sites/8/2025/01/2025-01-191.pdf . | Public evidence verified; adapter not implemented |
| `mersin_university_hospital_purchase` | Mersin Üniversitesi Hastane Kurumsal Satın Alma | Hospital homepage exposes “Kurumsal Satın Alma İlanları”; an ophthalmology/cataract purchase form was found at https://hastane.mersin.edu.tr/media/procurement_announcements/80055_SARF_MALZEME_ALIMI.pdf . | Public evidence verified; listing adapter not implemented |
| `firat_hospital_purchase` | Fırat Üniversitesi Hastane Döner Sermaye | Official unit page confirms hospital purchasing, tender and direct-purchase units: https://donersermy.firat.edu.tr/calisanlarimiz.aspx . An ophthalmology direct-price research sheet is archived at https://donersermy.firat.edu/dosyalar/G%C3%96Z%20HASTALIKLARI%201215%20SONU%C3%87.pdf . The tender listing page probe timed out. | Catalog-only; listing endpoint not verified |
| `medipol_university_procurement` | İstanbul Medipol Üniversitesi İhale ve Tedarik Yönetim Ofisi | Official public listing: https://www.medipol.edu.tr/universite/ihaleler . Dated current tender entries and historical ophthalmic device acquisitions (2024 OCT angiography; 2023 eye ultrasound/topography/biometry) are publicly accessible. | Public listing verified; adapter/production scan not implemented |
| `acibadem_university_purchase` | Acıbadem Mehmet Ali Aydınlar Üniversitesi Satın Alma | Official public tender announcement for biomedical device acquisition: https://www.acibadem.edu.tr/duyurular/2025-02-biyomedikal-cihaz-mal-alimi-ihalesi . The archive/index and adapter behavior remain unverified. | Public evidence verified; adapter not implemented |
| `koc_university_hospital_procurement` | Koç Üniversitesi Hastanesi Online İhale Platformu | Official public online tender portal: https://ois.kuh.ku.edu.tr/ ; recent medical-gas notices are visible in public discovery. | Public evidence verified; adapter not implemented |

## Private-sector discovery aid

- `medicalzone` is catalogued as a non-official aggregator. Its public landing page advertises medical/dental purchasing requests, but the institution identities and detailed tender listings are gated behind registration. Do not count it as a hospital procurement portal or rely on its notices without verifying the original publisher.

## Independent/private eye-care institution discovery backlog

These are institution targets, **not** verified procurement-source records and must not be included in source-portal KPI totals until a purchasing channel is located and checked:

- Dünya Göz
- Veni Vidi Göz
- Ekol Göz / Ekol Hospital
- Acıbadem (one archived tender announcement verified; ongoing procurement feed not verified)
- Memorial
- Medicana
- Liv Hospital
- MLP Care / Medical Park

No stable public purchasing channel was verified for these targets in this pass. Do not activate adapters or infer portal URLs from general marketing pages.

## Next discovery work

1. Locate each target's procurement / supplier / purchase-unit page or official tender channel.
2. Record canonical listing URL and evidence of public access; classify login-only, non-public, timeout and not-found separately.
3. Implement conservative adapters only after endpoint behavior and terms are reviewed.
4. Populate independent recall benchmark from reviewed notices and keep source scan-ledger evidence distinct.


## Additional verified discovery — 30 November 2026

- `ankara_municipal_purchase`: official current tender index https://www.ankara.bel.tr/ihaleler; public listing verified. Item-level relevance and adapter remain unverified.
- `kahramanmaras_municipal_purchase`: official tender index https://kahramanmaras.bel.tr/ihale-ilanlari; current dated listings verified. Item-level relevance and adapter remain unverified.
- `kizilay_supplier_portal`: Kızılay notice pages link http://tedarikciportali.kizilay.org.tr/ as the e-tender submission portal; direct public access remains unverified and is catalog-only.
- `saglikbank`: public landing page advertises health procurement notice aggregation; catalogued as a non-official discovery aid, not a source of record.
- USHAŞ supplier-system information/registration page is publicly accessible; supplier/tender detail access and adapter are still unverified. Public-page status is not a claim of open notice listing access.



## Additional municipal source discovery — 30 November 2026

- `bursa_municipal_purchase`: https://www.bursa.bel.tr/ihale — official live public tender listing; adapter and item-level ophthalmology relevance unverified.
- `mersin_municipal_purchase`: https://www.mersin.bel.tr/ihaleler — official current tender/archive listing; adapter and item-level ophthalmology relevance unverified.



## Additional university-hospital source discovery — 30 November 2026

| Source key | Official/public page | Evidence and boundary |
|---|---|---|
| `gazi_hospital_purchase` | https://ihale.gazi.edu.tr/Public/Index | Public hospital list; current ophthalmology and biomedical notices are visible. Page disclaimer says the online information is for vendor information and not an official legal notice; confirm details with the institution. Adapter not implemented. |
| `esogu_hospital_purchase` | https://hastaneihale.ogu.edu.tr/ | Public hospital tender/direct-purchase index; current dated notices visible. Adapter and ophthalmology relevance not verified. |
| `ankara_tipsarf_procurement` | https://tipsarf.medicine.ankara.edu.tr/home/directsupply | Public direct-purchase listings for Ankara University Health Application and Research Hospitals, with current entries and separate notice categories. Adapter not implemented. |
| `ankara_university_procurement` | https://ihale.ankara.edu.tr/ | Official public institutional tender portal; archive is accessible, while active count is currently displayed as zero. Adapter not implemented. |
| `erciyes_hospital_purchase` | https://hastaneler.erciyes.edu.tr/c/47-1/satin-alma | Public purchasing-unit information confirms tender/direct-purchase responsibilities for medical devices and supplies, but no public notice-list endpoint was located. Catalog-only; public notice access remains unverified. |

These are source-discovery records, not adapter or live-scan claims. Gazi's own portal disclaimer is retained in the source notes to avoid treating its listing as a legally authoritative notice.


## Public listing verification — 30 November 2026

- `deu_hospital_purchase`: `https://hastane.deu.edu.tr/index.php/ihaleler.html` and linked year archives were fetched and display dated official hospital purchase/direct-purchase entries, including equipment and ophthalmology-adjacent notices. Marked public-access verified; adapter and production scan remain unverified. Evidence: https://hastane.deu.edu.tr/index.php/ihaleler.html
- `istanbul_university_piyasa`: `https://piyasa.istanbul.edu.tr/index.php` was fetched and displays current market-research entries from İstanbul Üniversitesi İstanbul Hastanesi, including medical-material supply and device-repair requests. Public listing access is verified; detailed specification documents may require login, and no adapter/production scan is claimed. Evidence: https://piyasa.istanbul.edu.tr/index.php


## Public hospital source discovery — 30 November 2026

- `yuregir_hospital_purchase`: https://yuregirdh.saglik.gov.tr/TR-1580608/dogrudan-temin-ilanlar.html — official Yüreğir State Hospital direct-purchase listing fetched; current PDF notices are visible, including an ophthalmology-adjacent eye-lens purchase. Separate tender and 22/F listings are linked from the hospital purchase menu. Listing public access verified; adapter and production scan not implemented. Source remains catalog-only.


## Catalog-only discovery lead — 30 November 2026

- `corum_erololcok_purchase`: https://corumeah.saglik.gov.tr/TR-803399/ — official Çorum Erol Olçok Eğitim ve Araştırma Hastanesi page displays external/internal purchase-tracking and tender-announcement menu items. Exact linked endpoints have not yet been resolved, so this is not marked public-listing verified and no adapter or scan is claimed.


## Catalog-only ophthalmology purchasing discovery — 30 November 2026

- `adan_5ocak_hospital_purchase`: https://5ocakdh.saglik.gov.tr/siteagaci — search-indexed official site-tree content lists multiple eye-related purchases (IOL, eye-lens, and ophthalmic laser-lens items). Direct fetch of the site-tree page timed out. The hospital purchase-unit page https://5ocakdh.saglik.gov.tr/TR-1472285/satin-alma-birimi.html and historical eye-lens notice https://5ocakdh.saglik.gov.tr/TR-1321635/goz-ameliyatlari-icin-cok-acil-tek-parca-goz-lensi-alimi.html are accessible. The stable public listing endpoint remains unverified; catalog-only, no adapter or scan.


## Additional public-hospital discovery — 30 November 2026

| Source key | Official evidence | Status / boundary |
|---|---|---|
| bozok_hospital_purchase | https://hastane.bozok.edu.tr/ — individually accessible ophthalmology purchases include lens, surgical instruments and diagnostic-device notices. | Catalog-only; stable public listing endpoint not verified. |
| bursa_city_hospital_purchase | https://bursasehir.saglik.gov.tr/TR-482743/dogrudan-temin-ilanlari.html and https://bursasehir.saglik.gov.tr/TR-482741/22f-hasta-basi-toplu-alim-ilanlari.html — official purchasing pages and menu links are public. | Catalog-only; listing contents/feed behavior not yet verified. |
| adanakarsiyaka_hospital_purchase | https://adanakarsiyakadh.saglik.gov.tr/TR-1190556/dogrudan-temin-ilanlar.html — current public direct-purchase list, including a Fako market-cost request. | Public listing verified; adapter/production scan not implemented. |
| cerkezkoy_hospital_purchase | https://cerkezkoydh.saglik.gov.tr/TR-1407840/oftalmik-tekli-goz-ortusu--alimi.html — official 2026 list includes ophthalmic drape and eye-related purchase notices. | Public notice/archive verified; adapter/production scan not implemented. |
| ulucanlar_eye_hospital_purchase | https://ulucanlargozeah.saglik.gov.tr/TR-67565/satin-alma.html — official purchase-unit page. | Catalog-only; no public listing endpoint confirmed. |
| cukurova_state_hospital_purchase | https://cukurovadh.saglik.gov.tr/TR-1479436/diger-dogrudan-temin-alimlar-2025-veoncesi.html — official historic direct-purchase archive with public PDF links. | Public archive verified; historic (2025 and earlier), not a current feed; adapter/scan not implemented. |

These six records were checked against the existing registry and target inventory before promotion. They are source records, not production scan claims. No adapter was enabled.


## Kayseri City Hospital — public ophthalmology purchasing archive verified — 30 November 2026

- `kayseri_city_hospital_purchase`: https://kayserisehir.saglik.gov.tr/TR-199366/dogrudan-temin-alimlari.html is the official monthly 22/D direct-purchase archive index. The index currently links 2026 monthly notices. Public eye-related examples were verified in the February archive (eye sponge and ophthalmic solution), June archive (eye-clinic supplies and SF6 intraocular gas), and July archive (25-gauge chandelier illumination probe): https://kayserisehir.saglik.gov.tr/TR-1467962/2026-yili-subat-ayi-22d-dogrudan-temin-alimlari.html?Sayfa=7 ; https://kayserisehir.saglik.gov.tr/TR-1548693/2026-yili-haziran-ayi-22-d-dogrudan-temin-alimlari.html?Sayfa=4 ; https://kayserisehir.saglik.gov.tr/TR-1565855/2026-yili-temmuz-ayi-22d-dogrudan-temin-alimlari.html?Sayfa=6 .
- Status: public listing verified; source registry and target inventory updated. The endpoint is a month-index/archive pattern requiring multi-page collection. No source-specific adapter, runtime configuration, or production scan is claimed.


## Medipol and Akdeniz — public purchasing endpoints verified — 30 November 2026

- `medipol_university_procurement`: https://www.medipol.edu.tr/universite/ihaleler — official public tender listing with dated current entries. Historical ophthalmology-device notices: 2024 Göz OCT Anjiografi Kombine Cihazı (https://www.medipol.edu.tr/duyurular/goz-oct-anjiografi-kombine-cihazi-alimi-ihale-ilani) and 2023 Göz Ultrason/Kornea Topografi/Biyometri (https://www.medipol.edu.tr/duyurular/tc-istanbul-medipol-universitesi-goz-ultrason-cihazi-ile-kornea-topografi-ve-biyometri). Public access verified; adapter/production scan not implemented.
- `akdeniz_hospital_procurement`: https://hastanelab.akdeniz.edu.tr/HbysWeb/ESatinalma/Ihaleler.aspx — official e-MIA-MED public tender index; public DetayliArama page also verified. A public 2024 ophthalmology purchase detail (https://hastanelab.akdeniz.edu.tr/HbysWeb/ESatinalma/IhaleDetayi.aspx?ihaleno=46172) lists 19 ophthalmic items. Public access verified; adapter/production scan not implemented.


## Trakya University hospital purchasing listing — 30 November 2026

- `trakya_university_procurement`: https://ihale.trakya.edu.tr/ihale-ilanlari/tumu/2 — official search-indexed listing displays dated procurement entries (including 18 September and 28 August 2026 notices). Direct fetch of the listing timed out during this pass, so this verification is limited to the official indexed page content; the portal endpoint is recorded as public-access verified, but no adapter, configuration, or production scan is claimed.


## Sivas State Hospital — ophthalmology purchasing list verified — 30 November 2026

- `sivas_state_hospital_purchase`: https://sivasdh.saglik.gov.tr/TR,524990/dogrudan-temin.html — official public direct-purchase list was directly opened and its linked PDF list inspected. Relevant eye-related examples on the page include Göz Cerrahi Bıçakları (November 2026), Binoküler Mikroskop (July 2026), İntraoküler Lens (July 2026), and Optik Cihazı Bakım Onarım (July/October 2026).
- Status: public listing verified. The generic adapter smoke attempt returned `ValueError`; the root cause is not confirmed and the adapter is not implemented/configured for this source. The source remains disabled by default and is not in the VPS runtime allowlist. No production scan is claimed.

## Adıyaman Eğitim ve Araştırma Hastanesi public procurement index — 30 November 2026

- `adiyaman_eah_purchase`: https://adiyamaneah.saglik.gov.tr/TR-1028420/satinalma--ihale-duyurulari.html — the official index displays recurring dated direct-purchase notices, including 30 November, 23 November, 16 November and earlier 2026 entries. Public listing access verified from the page; ophthalmology-specific item relevance has not been established in this discovery pass.
- Status: source catalogued and public-access verified; adapter remains unimplemented, disabled and unconfigured. No production scan is claimed.

## Selçuk University Faculty of Medicine Hospital — official indexed procurement listing — 30 November 2026

- `selcuk_university_hospital_purchase`: https://hastane.selcuk.edu.tr/ihaleler — official hospital tender index. Search-indexed current notice entries are visible, including dated medical-device unit purchasing notices. Direct fetch of the index timed out during this pass.
- Status: source and target catalogued, but public-listing access remains **not verified** because the page could not be directly fetched. Adapter, runtime configuration and production scan are not implemented or claimed.

## Seyhan State Hospital — public ophthalmology purchasing listing verified — 30 November 2026

- `seyhan_state_hospital_purchase`: https://seyhandh.saglik.gov.tr/TR-345048/dogrudan-temin--satin-alma.html — official Seyhan State Hospital purchasing list. The public page includes a “GÖZ CERRAHİ SETİ YAKLAŞIK MALİYET” entry and dated purchase notices. Listing access verified from the directly opened official page.
- Status: source and target catalogued; public listing verified. No adapter, runtime configuration, or production scan is claimed.

## Ege University Hospital DSIM purchasing-menu discovery — 30 November 2026

- `ege_university_dsim_purchase`: https://donersermaye.ege.edu.tr/ — official Ege University Döner Sermaye homepage and indexed page content show a `SATINALMA İLANLARI` menu under the purchasing unit. Exact listing URL and public listing behavior remain unresolved; direct page fetch timed out during this pass.
- Status: catalog-only discovery candidate and target inventory entry. Public-access status remains not verified; no adapter, configuration or production scan is claimed. Evidence references: https://donersermaye.ege.edu.tr/ and https://donersermaye.ege.edu.tr/tr-13067/ihale_birimi.html

## Adana Dr. Ekrem Tok Ruh Sağlığı ve Hastalıkları Hastanesi — public direct-purchase listing verified — 30 November 2026

- `dr_ekrem_tok_purchase`: https://ekremtokrsh.saglik.gov.tr/TR-402815/dogrudan-temin-ilanlari.html — the official page was directly opened on 2026-11-30 and displays dated direct-purchase PDF entries, including current November 2026 notices. A historical `Göz Acil Yıkama Kiti` entry is also visible in the listing archive (January 2026).
- Status: source and target catalogued; public listing verified. The eye-related item is historical and does not establish current ophthalmology-specific relevance. Adapter, runtime configuration and production scan remain unimplemented.


## Sincan EAH and Yüreğir target reconciliation — 30 November 2026

- `sincan_eah_purchase`: https://sincaneah.saglik.gov.tr/TR-1302310/dogrudan-temin-ilanlari.html — official SBÜ Sincan EAH purchase page; official menu links the direct-purchase list and the 22-F patient-based purchase list. The pages are public, but the direct-purchase page currently exposes an archive link for 2025; current 2026 notice content was not confirmed in this pass. Public-page access verified, no adapter or production scan claimed.
- `yuregir_hospital_purchase` already exists in the registry and was directly verified at https://yuregirdh.saglik.gov.tr/TR-1580608/dogrudan-temin-ilanlar.html; the page includes dated ophthalmology-related purchases, including eye lenses. This change reconciles it into target inventory rather than creating a duplicate source.
- Duplicate check: registry and target inventory were inspected before branch creation; no Sincan target/source or Yüreğir target row existed. Sincan is a new registry record; Yüreğir is inventory reconciliation only.
- Inventory change: 53 -> 55 targets, source-catalogued 19 -> 21, target-only remains 34. No adapter or runtime configuration changed.

## Başkent Üniversitesi purchasing portal — 30 November 2026

- `baskent_university_procurement`: https://satinalma.baskent.edu.tr/kw/ — official public purchasing page with current direct-purchase notices. The public listing includes medical-device acquisitions (examples shown on the current listing include patient-heating and handheld pulse-oximeter devices). A separate official search result also surfaces hospital purchases such as dermatology products, but an ophthalmology-specific notice was not confirmed in this pass.
- Status: public listing access verified; ophthalmology item-level relevance remains unconfirmed. Adapter, runtime configuration and production scan are not implemented or claimed.
- Duplicate check: neither this source key nor a Başkent target row was present in main registry or target inventory before this change.
- Inventory delta: 55 -> 56 targets; source-catalogued 21 -> 22; target-only remains 34. Registry delta: 81 -> 82; public verified 39 -> 40. Adapter/configured/production scan counts unchanged.


## Okan and Yeditepe university-hospital procurement listings; Biruni target-only — 30 November 2026

- `okan_university_hospital_procurement`: https://www.okan.edu.tr/ihale/ — official public tender index directly opened. The index lists dated hospital procurement entries, including a 413-item medical-consumables tender and a 130-item medicine/serum procurement. Ophthalmology-specific relevance is not confirmed.
- `yeditepe_university_hospital_procurement`: https://yeditepe.edu.tr/tr/ihale-duyurulari — official public tender listing directly opened; dated hospital and medical-device procurement entries are visible. Ophthalmology-specific relevance is not confirmed.
- Both listing sources are catalogued and public-access verified; adapters, runtime configuration and production scans are not implemented or claimed.
- `biruni_university_hospital`: official purchasing-directorate page https://www.biruni.edu.tr/idari-birimler/satinalma-direktorlugu was found, but no stable public notice-list endpoint was located. It remains target-only, not a source/adapter.
- Duplicate check: main registry, target inventory and open PR list were checked before branch creation; no Okan, Yeditepe or Biruni target/source keys were present. No adapter or allowlist changes.
- Inventory delta from post-Başkent main: 56 -> 59 targets; source-catalogued 22 -> 24; target-only 34 -> 35. Registry: 82 -> 84; public verified 40 -> 42. Adapter/configured/production-scan counts unchanged.


## EKAP and Bezmialem probe blockers — 30 November 2026

- EKAP probe: `ekap.kik.gov.tr` DNS resolved in the CI probe to `94.55.123.183`, but TLS handshakes failed for the default, TLS 1.2 and TLS 1.3 probe modes with `SSLV3_ALERT_HANDSHAKE_FAILURE`. The official bulletin-download page is browser-accessible and displays the 30 November 2026 bulletin page, but this does not prove the collector endpoint can be fetched from the VPS. EKAP remains unconfigured and no scan/adapter success is claimed.
- Bezmialem probe: CI DNS resolved `bezmialem.edu.tr` to `84.51.3.104`; default/TLS 1.2 negotiation succeeded, while TLS 1.3 failed. The production scan ledger in the deployment/collection workflow logs records `gaierror errno=-2 (Name or service not known)` for `bezmialem_ihale`, with two retries and zero fetched notices. This indicates a resolver failure in the VPS collection context, not proof that the public site is unavailable; the root cause remains unconfirmed. Do not pin the IP or claim a fix until the VPS resolver/container DNS is diagnosed and retested.
- Production scan workflow evidence: repeated six-source success/one-source-error summaries (the single error is Bezmialem) are limited to workflow log evidence; direct SSH and independent live-ledger access from this environment are not available. CI source smoke is not production scan evidence.


## Yozgat Bozok public listing verification and KSU source discovery — 30 November 2026

- `bozok_hospital_purchase`: https://hastane.bozok.edu.tr/ — the official hospital homepage directly opened. Its current direct-purchase section shows dated notices (including 30 November 2026); official individual eye-related notices are independently accessible (autorefractor/keratometer with non-contact tonometer, eye surgery table, lens and other diagnostic/device purchases). Public listing access is verified; no adapter, runtime configuration or production scan is claimed. The existing target is reconciled and promoted from catalog-only to public-listing-verified.
- `ksu_hospital_purchase`: https://hastane.ksu.edu.tr/satinalma-ilanlar/ — the official Kahramanmaraş Sütçü İmam University hospital page directly opened. It exposes separate Döner Sermaye Doğrudan Temin, İhale and Hospital Budget sections with dated entries; public-listing access verified. A new source and target are catalogued, with adapter/configuration/production scan disabled. Ophthalmology-specific item relevance is not confirmed.
- Duplicate check: current main registry, target inventory and open PR list checked; no KSU source key or target row found. Existing Bozok source/target was updated rather than duplicated.
- KPI delta: registry 84 -> 85; public verified 42 -> 44; adapter/configured 7 -> 7; target inventory 59 -> 60; source-catalogued targets 24 -> 25; target-only 35 unchanged. Scan-ledger, recall and dedup benchmark metrics unchanged.

## Kızılay Lojistik public announcement listing verified — 30 November 2026

- `kizilay_logistics`: https://kizilaylojistik.com.tr/ihale-duyurulari — the official Kızılay Lojistik page directly opened; a dated October 2026 purchase announcement for Sahra Hastanesi supplies is visible. This verifies public access to the announcement page, not a continuously current feed or ophthalmology relevance.
- Status: existing source registry key promoted to public-listing-verified and reconciled to target inventory. Adapter, runtime configuration and production scan remain unimplemented.
- Duplicate check: the existing source key was reused; no duplicate source was created.

## Adana 5 Ocak Devlet Hastanesi public purchasing index verified — 30 November 2026

- `adan_5ocak_hospital_purchase`: https://5ocakdh.saglik.gov.tr/TR-1054227/satin-alma.html — official paginated purchasing index opened directly on 2026-11-30; dated entries and page navigation are visible. Search-indexed entries show ophthalmology-related purchases, but this pass did not independently confirm item-level relevance from the live listing page.
- Status: existing registry source promoted to public-listing-verified, URL updated to the purchase index, and a target-inventory row reconciled. Adapter, runtime configuration and production scan remain unimplemented.


## Karadeniz Teknik Üniversitesi official direct-purchase listing verified — 30 November 2026

- `ktu_purchase_system`: https://online.ktu.edu.tr/ilanListesi.aspx — official “Satın Alma İlan Listesi” directly opened. The public table shows current dated notices (including 30 November 2026 entries); public listing access is verified. This is the university's general direct-purchase list, not a hospital-only or ophthalmology feed. Offer/login access and item-level ophthalmology relevance are not verified.
- Status: added to the source registry and discovery catalog as public-listing-verified, disabled, adapter-free; reconciled to a university target row. No production scan or adapter is claimed.
- Duplicate check: main registry, source catalog, target inventory and open PR list checked; no KTU source or target row existed.
- KPI delta proposed by this PR: registry 85 -> 86; public verified 46 -> 47; target inventory 62 -> 63; source-catalogued targets 27 -> 28; target-only remains 35. Adapter/configured/production scan counts unchanged.

## Selçuk Üniversitesi hospital listing — search-index evidence only, direct fetch remains blocked — 30 November 2026

- Existing source key `selcuk_university_hospital_purchase` remains `not_verified`. Official search-index results show the hospital's current “İhaleler” list and an ophthalmology clinic purchase entry, but direct fetch of the canonical listing returned 502 and a linked notice timed out. Do not promote its public-access status or implement an adapter until direct listing behavior is independently verified.
- Evidence: https://hastane.selcuk.edu.tr/ihaleler and indexed eye-related notice https://hastane.selcuk.edu.tr/index.php/portfolio/yrd-doc-omer-faruk-cicek/assets/img/panel/uploads/ihaleler/2026-09-08_10-15-46_105545.rtf


## Kilis Devlet Hastanesi direct-purchase listing verified — 30 November 2026

- `kilis_state_hospital_purchase`: https://kilisism.saglik.gov.tr/TR-39787/dogrudan-temin.html — the official Kilis İl Sağlık Müdürlüğü site tree links a Kilis Devlet Hastanesi direct-purchase page. The direct listing was opened and displays dated purchase notices. The page is publicly accessible; item-level ophthalmology relevance has not been confirmed.
- Status: added to registry and official discovery catalog as public-listing-verified, disabled and adapter-free; reconciled to the target inventory. No production scan or adapter is claimed.
- Duplicate check: current main registry, source catalog, target inventory and open PR list were checked after PR #45 merged. No Kilis State Hospital source or target key was found.
- Evidence: https://kilisism.saglik.gov.tr/TR-49740/kilis-devlet-hastanesi.html and https://kilisism.saglik.gov.tr/TR-39787/dogrudan-temin.html
