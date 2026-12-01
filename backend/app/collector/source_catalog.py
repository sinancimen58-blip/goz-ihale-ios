"""Expanded catalogue of Turkish procurement discovery sources for Gözİhale.
Metadata only: this does not enable scraping. URLs are entry points; verify terms and actual endpoints before adapter implementation.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Source:
    key: str
    name: str
    url: str
    group: str
    official: bool = True
    notes: str = ""

SOURCES = [
 Source("ekap","EKAP","https://ekap.kik.gov.tr/","national"),
 Source("kik","Kamu İhale Kurumu","https://www.ihale.gov.tr/","national"),
 Source("dmo","Devlet Malzeme Ofisi","https://www.dmo.gov.tr/","national"),
 Source("ilan","ilan.gov.tr","https://www.ilan.gov.tr/","national"),
 Source("resmigazete","Resmî Gazete","https://www.resmigazete.gov.tr/","national"),
 Source("gtb","Ticaret Bakanlığı GTB e-İhale","https://www.turkiye.gov.tr/gtb-e-ihale","agency"),
 Source("mke","MKE e-İhale","https://www.turkiye.gov.tr/mke-eihale-8554","agency"),
 Source("vgm","Vakıflar Genel Müdürlüğü","https://www.vgm.gov.tr/ihaleler","agency"),
 Source("ted","TED Avrupa İhale Portalı","https://ted.europa.eu/","international"),
 Source("undp","UNDP Procurement","https://procurement-notices.undp.org/","international"),
 Source("ebrd","EBRD","https://www.ebrd.com/","international"),
 Source("worldbank","World Bank","https://www.worldbank.org/","international"),
 Source("iett","İETT İhale","https://iett.istanbul/tender/index","institution"),
 Source("pau_hospital_purchase","Pamukkale Üniversitesi Hastane Satın Alma","https://www.pau.edu.tr/ihale/tr","university_hospital",True,"Verified official hospital purchasing page; adapter URL and terms still need review."),
 Source("deu_hospital_purchase","Dokuz Eylül Üniversitesi Hastane Satın Alma","https://hastane.deu.edu.tr/index.php/ihaleler.html","university_hospital",True,"Official DEU hospital tender index discovered on the newer hastane.deu.edu.tr host; adapter and scan still unverified."),
 Source("uludag_esatinalma","Bursa Uludağ Üniversitesi Hastanesi e-Satın Alma","https://hastarandevu.uludag.edu.tr/HbysWeb/ESatinAlma/DetayliArama.aspx","university_hospital",True,"Official e-purchasing search portal discovered; interactive form/terms and adapter fit require review."),
 Source("alanya_hospital_procurement","Alanya Eğitim ve Araştırma Hastanesi procurement portal","https://ihaleportal.antalyasm.gov.tr/IFrames/AlanyaAlKUEAH","university_hospital",True,"Official provincial health portal frame discovered; portal behavior and scan adapter require review."),
 Source("trakya_university_procurement","Trakya Üniversitesi Hastane Satın Alma ve İhale Portalı","https://ihale.trakya.edu.tr/","university_hospital",True,"Official university procurement portal; public listings surfaced in discovery search on 2026-11-29, direct fetch timed out; catalog-only, adapter/scan unverified."),
 Source("bezmialem_ihale","Bezmialem Vakıf Üniversitesi İhale Duyuruları","https://bezmialem.edu.tr/tr/Sayfalar/idari/satinalma-direktorlugu/ihaleler.aspx","foundation_university_hospital",True,"Official public tender listing verified; generic HTML adapter enabled for title/context extraction."),
 Source("sivas_cumhuriyet_bap_purchase","Sivas Cumhuriyet Üniversitesi CÜBAP Satın Alma ve Yaklaşık Maliyet İlanları","https://cubap.cumhuriyet.edu.tr/satinalma","university",True,"Public purchase listing verified 2026-11-29; current upcoming notices surfaced; adapter/scan not yet validated."),
 Source("hacettepe_hospital_purchase","Hacettepe Üniversitesi Hastaneleri Satın Alma","https://www.hastane.hacettepe.edu.tr/satin-alma_132.html","university_hospital",True,"Public page verified; it states hospital purchasing is conducted via EKAP and does not provide a separate tender list."),
 Source("cukurova_university_procurement","Çukurova Üniversitesi İhale Arşivi","https://arsiv.cukurova.edu.tr/ihaleler/20260001","university",True,"Official archive link found, but direct fetch returned target_unreachable 2026-11-29; catalog-only."),
 Source("ushas","USHAŞ Tedarik Yönetim Sistemi","https://www.ushas.gov.tr/tedarik-yonetim-sistemi/","agency",True,"Supplier portal; public listing/access requirements remain to be reviewed."),
 Source("kizilay","Türk Kızılay İhale İlanları","https://www.kizilay.org.tr/IhaleIlanlari","institution",True,"Public listing page verified; supplier portal may be required for bidding."),
 Source("kizilay_logistics","Kızılay Lojistik İhale Duyuruları","https://kizilaylojistik.com.tr/ihale-duyurulari","institution",True,"Official public announcements page opened 2026-11-30; a dated 2026 purchase notice is visible. Current feed continuity and adapter not verified."),
 Source("tika","TİKA satın alma duyuruları","https://tika.gov.tr/","agency",True,"Official entry point; procurement-specific endpoint not verified."),
 Source("presidency_support","Cumhurbaşkanlığı destek hizmetleri","https://www.tccb.gov.tr/","agency",True,"Official entry point; procurement-specific endpoint not verified."),
 Source("yeniyuzyil_eihale","İstanbul Yeni Yüzyıl Üniversitesi E-İhale","https://ihale.yeniyuzyil.edu.tr/","foundation_university_hospital",True,"Public notice list verified; generic HTML adapter enabled for title/context extraction, while some documents may require login."),
 Source("tinaztepe_purchase","İzmir Tınaztepe Üniversitesi Satın Alma ve Ambar Birimi","https://tinaztepe.edu.tr/satin-alma-ve-ambar-birimi","foundation_university_hospital",True,"Official purchase-unit page and a public notice page fetched 2026-11-29; no adapter or scan."),
 Source("atlas_purchase","İstanbul Atlas Üniversitesi Satın Alma Duyuruları","https://www.atlas.edu.tr/genel-sekreterlik-ve-idari-birimler","foundation_university_hospital",True,"Search discovery linked to purchasing announcements; direct page timed out 2026-11-29; public access remains unverified."),
 Source("baskent_university_procurement","Başkent Üniversitesi Hastaneleri ve Üniversite Satın Alma","https://satinalma.baskent.edu.tr/kw/","foundation_university_hospital",True,"Official public purchase page with current medical-device notices; ophthalmology relevance not confirmed, adapter and scan not implemented."),
 Source("okan_university_hospital_procurement","İstanbul Okan Üniversitesi Hastanesi İhale Duyuruları","https://www.okan.edu.tr/ihale/","foundation_university_hospital",True,"Official public tender index fetched 2026-11-30; current/dated hospital procurement listing includes medical consumables. No adapter or scan."),
 Source("yeditepe_university_hospital_procurement","Yeditepe Üniversitesi Hastaneleri İhale Duyuruları","https://yeditepe.edu.tr/tr/ihale-duyurulari","foundation_university_hospital",True,"Official public hospital tender list verified 2026-11-30; medical-device procurement entries are visible. No adapter or scan."),
 Source("ksu_hospital_purchase","Kahramanmaraş Sütçü İmam Üniversitesi Sağlık Uygulama ve Araştırma Hastanesi Satın Alma İlanları","https://hastane.ksu.edu.tr/satinalma-ilanlar/","university_hospital",True,"Official public direct-purchase and tender listing fetched 2026-11-30; dated notices are visible. No adapter or production scan."),
 Source("adan_5ocak_hospital_purchase","Adana 5 Ocak Devlet Hastanesi Satın Alma İlanları","https://5ocakdh.saglik.gov.tr/TR-1054227/satin-alma.html","public_hospital",True,"Official paginated public purchasing listing fetched 2026-11-30; dated entries and pagination are visible. No adapter or production scan."),

 Source("ktu_purchase_system","Karadeniz Teknik Üniversitesi Satın Alma İlan Listesi","https://online.ktu.edu.tr/ilanListesi.aspx","university",True,"Official public direct-purchase list opened 2026-11-30; dated entries are visible. Offer/login access and ophthalmology relevance not verified; no adapter or production scan."),
 Source("kilis_state_hospital_purchase","Kilis Devlet Hastanesi Doğrudan Temin İlanları","https://kilisism.saglik.gov.tr/TR-39787/dogrudan-temin.html","public_hospital",True,"Official Kilis State Hospital direct-purchase listing opened 2026-11-30; dated public entries visible. Ophthalmology relevance, adapter and production scan not confirmed."),
 Source("mersin_university_hospital_purchase","Mersin Üniversitesi Hastanesi Kurumsal Satın Alma İlanları","https://hastane.mersin.edu.tr/tr/","university_hospital",True,"Official hospital homepage and public procurement/cataract sample previously verified; indexed corporate purchase listing https://hastane.mersin.edu.tr/tr/kurumsal-satin-alma-ilanlari/ shows current dated entries, but direct fetch returned 502 on 2026-12-01. No adapter or production scan."),
 Source("konya_city_hospital_purchase","Konya Şehir Hastanesi Doğrudan Temin ve İhale İlanları","https://konyasehir.saglik.gov.tr/TR-760559/ihale-amp-dogrudan-temin-ilanlari.html","city_hospital",True,"Official purchase menu links direct-purchase and tender sections; direct-purchase page is iframe-backed and embedded listing behavior/content not verified. Catalog-only; no adapter or production scan."),
 Source("ankara_bilkent_city_hospital_purchase","Ankara Bilkent Şehir Hastanesi Satın Alma İlanları","https://ankarasehir.saglik.gov.tr/TR-408391/dogrudan-temin-ilanlari.html","city_hospital",True,"Official 22D direct-purchase listing fetched 2026-12-01; official menu links 22/F, tender notices and archive. No adapter or production scan; ophthalmology-specific relevance not established."),
 Source("ankara_etlik_city_hospital_purchase","Ankara Etlik Şehir Hastanesi İhale Birimi İlanları","https://etliksehir.saglik.gov.tr/TR-870251/ihale-birimi-ilanlari.html","city_hospital",True,"Official Ankara Etlik City Hospital procurement notice list directly fetched 2026-12-01; the page displays dated notices including medical equipment and surgical instruments. Public listing verified; ophthalmology-specific relevance, adapter and production scan not claimed."),
 Source("erciyes_hospital_dsim_purchase","Erciyes Üniversitesi Hastane Döner Sermaye Satın Alma İlanları","https://erudsim.erciyes.edu.tr/","university_hospital",True,"Official hospital purchase-list page fetched 2026-12-01; dated direct-purchase and tender notices are visible. Public listing verified; adapter and production scan not claimed."),
 Source("inonu_hospital_purchase","İnönü Üniversitesi Turgut Özal Tıp Merkezi İhale Duyuruları","https://www.inonu.edu.tr/ihale","university_hospital",True,"Official indexed list shows dated hospital notices; direct fetch timed out 2026-12-01. Catalog-only; no adapter or production scan."),
 Source("toros_state_hospital_purchase","Mersin Toros Devlet Hastanesi Satın Alma İlanları","https://torosdh.saglik.gov.tr/TR-921441/satin-alma.html","public_hospital",True,"Official purchase page directly opened 2026-12-01; dated medical-equipment and consumables notices visible. Catalogued, disabled, adapter-free and not production-scanned."),
 Source("sivas_numune_hospital_purchase","Sivas Numune Hastanesi Doğrudan Temin Alımları","https://sivasnumunedh.saglik.gov.tr/TR-1528731/dogrudan-temin-alimlari.html","public_hospital",True,"Official paginated direct-purchase list directly opened 2026-12-01; dated purchase entries visible, including autorefractometer paper; a linked October 2026 notice documents an otoscope-ophthalmoscope-rhinoscope purchase. Public listing verified; no adapter or production scan."),
 Source("yenimahalle_eah_purchase","Ankara Yıldırım Beyazıt Üniversitesi Yenimahalle EAH Satın Alma ve 22/F İlanları","https://yenimahalleeah.saglik.gov.tr/TR-395872/satin-alma.html","public_hospital",True,"Official hub and site tree confirm purchase/22-F notices; dated October 2026 notices indexed, but the recurring feed endpoint remains unresolved. Catalog-only."),
 Source("erzin_state_hospital_purchase","Erzin Devlet Hastanesi Doğrudan Temin İlanları","https://erzindh.saglik.gov.tr/TR-608304/dogrudan-temin.html","public_hospital",True,"Official direct-purchase page opened; dated listing content was not exposed in this pass. Catalog-only; no adapter or scan."),
 Source("cankiri_state_hospital_purchase","Çankırı Devlet Hastanesi 22/F Doğrudan Temin İlanları","https://cankiridh.saglik.gov.tr/TR-437637/dogrudan-temin-22-f.html","public_hospital",True,"Official 22/F page linked from purchasing menu; extraction timed out after page discovery. Catalog-only; no adapter or scan."),

 Source("ufuk_university_purchase","Ufuk Üniversitesi Satın Alma ve İhale Müdürlüğü Duyuruları","https://www.ufuk.edu.tr/home/duyurular/satin-alma-ve-ihale-mudurlugu-duyurulari","foundation_university_hospital",True,"Official public index lists two notices including 2026/7; public listing verified, but device relevance, adapter and production scan not confirmed."),
 Source("amasya_university_purchase","Amasya Üniversitesi İdari Mali İşler Daire Başkanlığı İhale Duyuruları","https://imidb.amasya.edu.tr/","university",True,"Official public index shows a dated medical-sarf/chemical purchase (2026/734862, 24 April 2026) and recurring notices. Listing verified; no adapter or production scan."),
 Source("konya_numune_hospital_purchase","Konya Numune Hastanesi Doğrudan Temin İlanları","https://konyanumumedh.saglik.gov.tr/TR-1516824/dogrudan-temin-ilanlari.html","public_hospital",True,"Official direct-purchase page opened 2026-12-01; table shows ten rows but the extracted notice fields are blank. Catalog-only; endpoint content not verified, no adapter or scan."),

 Source("sdu_hospital_purchase","Süleyman Demirel Üniversitesi Hastane Satın Alma Portalı","https://ihale.sdu.edu.tr/Ilanlar","university_hospital",True,"Official public search portal; discovery search exposes hospital-unit biomedical notices, but direct listing data is dynamic and needs endpoint validation. Catalog-only; no adapter/scan."),

 Source("cinar_state_hospital_purchase","Çınar İlçe Devlet Hastanesi Doğrudan Temin Alımları","https://cinardh.saglik.gov.tr/TR-1274644/dogrudan-temin-alimlar.html","public_hospital",True,"Official public listing reviewed 2026-12-01; page is dated 2026-04-08 and shows purchase documents. Listing access verified, but feed freshness, ophthalmology relevance, adapter and production scan are not confirmed."),
 Source("sarkoy_state_hospital_purchase","Şarköy Devlet Hastanesi Doğrudan Temin","https://sarkoydh.saglik.gov.tr/TR-1632753/dogrudan-temin.html","public_hospital",True,"Official purchasing page opened and dated 2026-11-17; no notice body extracted. Catalog-only; endpoint behavior, adapter and production scan remain unverified."),
 Source("balikesir_ism_direct_purchase","Balıkesir İl Sağlık Müdürlüğü Doğrudan Temin","https://balikesirism.saglik.gov.tr/TR-109482/dogrudan-temin.html","agency",True,"Official page shows a direct-purchase listing shell dated 2026-07-30, but no rows were extracted on 2026-12-01. Catalog-only; recurring feed, adapter and production scan unverified."),
 Source("balikesir_university_hospital_purchase","Balıkesir Üniversitesi Sağlık Uygulama ve Araştırma Hastanesi e-Satın Alma","https://hbys1.balikesir.edu.tr/MiaMedPortal/","university_hospital",True,"Official hospital portal shell exposes E-SATIN ALMA, but no public notice/list endpoint was resolved on 2026-12-01. Catalog-only; endpoint behavior, adapter and scan unverified."),

 Source("afsu_hospital_purchase","Afyonkarahisar Sağlık Bilimleri Üniversitesi Hastanesi Satın Alma ve Doğrudan Temin","https://hastane.afsu.edu.tr/ihale/","university_hospital",True,"Official archive search evidence includes dated November 2026 ophthalmology purchases; direct archive fetch timed out on 2026-12-01. Public listing evidence remains search-index verified; no adapter or production scan."),
 Source("firat_hospital_purchase","Fırat Üniversitesi Hastanesi Döner Sermaye Satın Alma ve İhale Birimi","https://donersermy.firat.edu.tr/satinalma.aspx","university_hospital",True,"Official listing search-index evidence includes dated Eye Diseases clinic procurement records; direct listing fetch timed out on 2026-12-01. Catalog-only; no adapter or production scan."),

 Source("comu_hospital_purchase","Çanakkale Onsekiz Mart Üniversitesi Hastanesi e-Satın Alma","https://onlinehastane.comu.edu.tr/HbysWeb/ESatinAlma/Ihaleler.aspx","university_hospital",True,"Official public e-Satın Alma portal exposes an open-tenders page and detailed-search form; notice rows and stable feed behavior not verified on 2026-12-01. Catalog-only; no adapter or production scan."),
 Source("dr_ersin_arslan_eah_purchase","Gaziantep Dr. Ersin Arslan Eğitim ve Araştırma Hastanesi Satın Alma","https://drersinarslaneah.saglik.gov.tr/TR-632421/satin-alma.html","public_hospital",True,"Official public purchase list opened 2026-12-01; visible dated ophthalmic MVR blade, ophthalmic solution and hydrophobic IOL notices. Listing verified; no adapter or production scan."),
 Source("adana_city_hospital_purchase","Adana Şehir Hastanesi Satın Alma İlanları","https://adanasehir.saglik.gov.tr/TR%2C46187/satinalma.html","city_hospital",True,"Official indexed purchasing page shows a two-item eye-material purchase; direct fetch timed out on 2026-12-01. Catalog-only until repeatable listing extraction is verified; no adapter or production scan."),
 Source("seyhan_state_hospital_purchase","Seyhan Devlet Hastanesi Doğrudan Temin Satın Alma","https://seyhandh.saglik.gov.tr/TR-345048/dogrudan-temin--satin-alma.html","public_hospital",True,"Official purchasing index directly opened 2026-12-01; current and dated entries include eye-surgery set, ocular equipment repair and ophthalmic material purchases. Listing verified; adapter, configured allowlist and production scan are not implemented."),
 Source("yuregir_hospital_purchase","Adana Yüreğir Devlet Hastanesi Doğrudan Temin ve İhale İlanları","https://yuregirdh.saglik.gov.tr/TR-1580608/dogrudan-temin-ilanlar.html","public_hospital",True,"Official direct-purchase list directly opened 2026-12-01; dated entries include Fako cassette/disposable, ophthalmic drapes and eye-pad items. Listing verified; pagination/document extraction repeatability, adapter and production scan remain unvalidated."),
]

# Institution pages are added dynamically as configured source URLs (e.g. hospitals,
# universities, provincial directorates, city hospitals and municipalities).
AGGREGATORS = [
 Source("ihaletara","İhaleTara","https://ihaletara.com/","aggregator",False,"Discovery aid only; verify at original publisher."),
 Source("ihale365","İhale365","https://ihale365.com/","aggregator",False,"Discovery aid only; verify at original publisher."),

]
