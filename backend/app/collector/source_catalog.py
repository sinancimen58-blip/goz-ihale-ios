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
 Source("bezmialem_ihale","Bezmialem Vakıf Üniversitesi İhale Duyuruları","https://bezmialem.edu.tr/tr/Sayfalar/ihaleler/BVU2026037.aspx","foundation_university_hospital",True,"Public tender page and menu listing verified 2026-11-29; source-specific adapter and scan remain unverified."),
 Source("sivas_cumhuriyet_bap_purchase","Sivas Cumhuriyet Üniversitesi CÜBAP Satın Alma ve Yaklaşık Maliyet İlanları","https://cubap.cumhuriyet.edu.tr/satinalma","university",True,"Public purchase listing verified 2026-11-29; current upcoming notices surfaced; adapter/scan not yet validated."),
 Source("hacettepe_hospital_purchase","Hacettepe Üniversitesi Hastaneleri Satın Alma","https://www.hastane.hacettepe.edu.tr/satin-alma_132.html","university_hospital",True,"Public page verified; it states hospital purchasing is conducted via EKAP and does not provide a separate tender list."),
 Source("cukurova_university_procurement","Çukurova Üniversitesi İhale Arşivi","https://arsiv.cukurova.edu.tr/ihaleler/20260001","university",True,"Official archive link found, but direct fetch returned target_unreachable 2026-11-29; catalog-only."),
 Source("ushas","USHAŞ Tedarik Yönetim Sistemi","https://www.ushas.gov.tr/tedarik-yonetim-sistemi/","agency",True,"Supplier portal; public listing/access requirements remain to be reviewed."),
 Source("kizilay","Türk Kızılay İhale İlanları","https://www.kizilay.org.tr/IhaleIlanlari","institution",True,"Public listing page verified; supplier portal may be required for bidding."),
 Source("tika","TİKA satın alma duyuruları","https://tika.gov.tr/","agency",True,"Official entry point; procurement-specific endpoint not verified."),
 Source("presidency_support","Cumhurbaşkanlığı destek hizmetleri","https://www.tccb.gov.tr/","agency",True,"Official entry point; procurement-specific endpoint not verified."),
]

# Institution pages are added dynamically as configured source URLs (e.g. hospitals,
# universities, provincial directorates, city hospitals and municipalities).
AGGREGATORS = [
 Source("ihaletara","İhaleTara","https://ihaletara.com/","aggregator",False,"Discovery aid only; verify at original publisher."),
 Source("ihale365","İhale365","https://ihale365.com/","aggregator",False,"Discovery aid only; verify at original publisher."),
]
