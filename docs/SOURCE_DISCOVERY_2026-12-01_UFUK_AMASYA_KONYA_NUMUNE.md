# Official procurement source discovery — 1 December 2026

This pass catalogues three distinct official purchasing sources after checking the current main registry, source catalog, target inventory, and open-PR state. No adapters, runtime configuration, or production scans are claimed.

## Ufuk Üniversitesi
- Official purchasing notices: https://www.ufuk.edu.tr/home/duyurular/satin-alma-ve-ihale-mudurlugu-duyurulari
- The public index lists two notices, including the 2026/7 student/personnel transportation service procurement.
- Public listing is verified; biomedical/ophthalmology relevance is not established in this pass.

## Amasya Üniversitesi
- Official İdari Mali İşler Daire Başkanlığı index: https://imidb.amasya.edu.tr/
- The official listing shows a dated “Tıbbi Sarf ve Kimyasal Malzeme Satın Alınacaktır” notice (2026/734862, 24 April 2026), plus recurring procurement entries.
- Public listing is verified; eye-specific relevance is not established. The notice-detail fetch timed out, so the evidence is the official listing/index.

## Konya Numune Hastanesi
- Official direct-purchase page: https://konyanumumedh.saglik.gov.tr/TR-1516824/dogrudan-temin-ilanlari.html
- The page opened and rendered ten rows, but the extracted notice fields were blank. Keep public listing status not_verified until the content/endpoint behavior is independently verified.

## Reconciliation
- Source keys: ufuk_university_purchase, amasya_university_purchase, konya_numume_hospital_purchase.
- Target IDs: ufuk_university, amasya_university, konya_numume_hospital.
- Public listing verified: 2 (Ufuk, Amasya); not verified: 1 (Konya Numune).
- Adapter / configured / production scan: 0.
- No endpoint adapter was implemented because behavior and relevance need further validation.
