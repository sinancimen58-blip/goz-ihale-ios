"""Private-sector ophthalmology procurement target inventory.

Targets are organization-level discovery entries only. Their procurement channels are
not assumed public or verified; a source must be reviewed before live activation.
"""
EYE_SPECIALIST_TARGETS = [
    {"key":"dunyagoz","name":"Dünyagöz Hastaneler Grubu","url":"https://www.dunyagoz.com/tr","sector":"private_eye_hospital","channel_status":"procurement_channel_unverified"},
    {"key":"venividigoz","name":"Veni Vidi Göz","url":"https://venividigoz.com/","sector":"private_eye_hospital","channel_status":"procurement_channel_unverified"},
    {"key":"mayagoz","name":"Maya Göz","url":"https://www.mayagoz.com/","sector":"private_eye_hospital","channel_status":"procurement_channel_unverified"},
    {"key":"kudretgoz","name":"Kudret Göz","url":"https://www.kudretgoz.com.tr/","sector":"private_eye_hospital","channel_status":"procurement_channel_unverified"},
    {"key":"troyagoz","name":"Troya Göz","url":"https://www.troyagoz.com/","sector":"private_eye_hospital","channel_status":"procurement_channel_unverified"},
    {"key":"retinagoz","name":"Retina Göz Hastanesi (Bursa)","url":"https://www.retinagozhastanesi.com/","sector":"private_eye_hospital","channel_status":"procurement_channel_unverified"},
    {"key":"cukurovagoz","name":"Çukurova Göz Hastanesi","url":"https://cukurovagoz.com.tr/","sector":"private_eye_hospital","channel_status":"procurement_channel_unverified"},
]
PRIVATE_HOSPITAL_GROUPS = [
    {"key":"acibadem","name":"Acıbadem Sağlık Grubu","url":"https://www.acibadem.com.tr/TR/","sector":"private_hospital_group","channel_status":"procurement_channel_unverified"},
    {"key":"memorial","name":"Memorial Sağlık Grubu","url":"https://www.memorial.com.tr/","sector":"private_hospital_group","channel_status":"procurement_channel_unverified"},
    {"key":"medicana","name":"Medicana Sağlık Grubu","url":"https://www.medicana.com.tr/","sector":"private_hospital_group","channel_status":"procurement_channel_unverified"},
    {"key":"medicalpark","name":"Medical Park Hastaneler Grubu","url":"https://www.medicalpark.com.tr/","sector":"private_hospital_group","channel_status":"procurement_channel_unverified"},
    {"key":"liv","name":"Liv Hospital","url":"https://www.livhospital.com/","sector":"private_hospital_group","channel_status":"procurement_channel_unverified"},
    {"key":"florence","name":"Grup Florence Nightingale","url":"https://www.florence.com.tr/","sector":"private_hospital_group","channel_status":"procurement_channel_unverified"},
    {"key":"anadolu","name":"Anadolu Sağlık Merkezi","url":"https://www.anadolusaglik.org/","sector":"private_hospital_group","channel_status":"procurement_channel_unverified"},
    {"key":"guven","name":"Güven Hastanesi","url":"https://www.guven.com.tr/","sector":"private_hospital_group","channel_status":"procurement_channel_unverified"},
    {"key":"hisar","name":"Hisar Hospital Intercontinental","url":"https://www.hisarhospital.com/","sector":"private_hospital_group","channel_status":"procurement_channel_unverified"},
    {"key":"bayindir","name":"Bayındır Sağlık Grubu","url":"https://www.bayindirhastanesi.com.tr/","sector":"private_hospital_group","channel_status":"procurement_channel_unverified"},
    {"key":"koru","name":"Koru Sağlık Grubu","url":"https://www.koruhastanesi.com/","sector":"private_hospital_group","channel_status":"procurement_channel_unverified"},
]
FOUNDATION_HOSPITAL_TARGETS = [
    {"key":"baskent_university","name":"Başkent Üniversitesi Hastaneleri","url":"https://www.baskent.edu.tr/","sector":"foundation_university_hospital","aliases":["Başkent Üniversitesi sağlık kuruluşları"],"channel_status":"procurement_channel_unverified"},
    {"key":"bezmialem","name":"Bezmialem Vakıf Üniversitesi Hastaneleri","url":"https://bezmialem.edu.tr/tr","procurement_url":"https://bezmialem.edu.tr/tr/Sayfalar/ihaleler/BVU2026037.aspx","sector":"foundation_university_hospital","aliases":["Bezmialem Vakıf Üniversitesi","Vakıf Gureba","Bezmiâlem Hastanesi"],"channel_status":"public_page_verified"},
    {"key":"yeditepe_university","name":"Yeditepe Üniversitesi Hastaneleri","url":"https://www.yeditepe.edu.tr/tr","sector":"foundation_university_hospital","aliases":["Yeditepe Üniversitesi sağlık kuruluşları"],"channel_status":"procurement_channel_unverified"},
    {"key":"koc_university","name":"Koç Üniversitesi Hastanesi","url":"https://www.ku.edu.tr/","sector":"foundation_university_hospital","aliases":["Koç Üniversitesi sağlık kuruluşları"],"channel_status":"procurement_channel_unverified"},
    {"key":"acibadem_university","name":"Acıbadem Üniversitesi Hastaneleri","url":"https://www.acibadem.edu.tr/","sector":"foundation_university_hospital","aliases":["Acıbadem Mehmet Ali Aydınlar Üniversitesi"],"channel_status":"procurement_channel_unverified"},
    {"key":"medipol_university","name":"Medipol Üniversitesi Hastaneleri","url":"https://www.medipol.edu.tr/","sector":"foundation_university_hospital","aliases":["İstanbul Medipol Üniversitesi","Medipol sağlık kuruluşları"],"channel_status":"procurement_channel_unverified"},
    {"key":"biruni","name":"Biruni Üniversitesi Hastanesi","url":"https://www.biruni.edu.tr/","sector":"foundation_university_hospital","aliases":["Biruni Üniversitesi sağlık kuruluşları"],"channel_status":"procurement_channel_unverified"},
    {"key":"istinye_university","name":"İstinye Üniversitesi Hastaneleri","url":"https://www.istinye.edu.tr/","sector":"foundation_university_hospital","aliases":["İstinye Üniversitesi sağlık kuruluşları"],"channel_status":"procurement_channel_unverified"},
    {"key":"lokmanhekim_university","name":"Lokman Hekim Üniversitesi Hastaneleri","url":"https://www.lokmanhekim.edu.tr/","sector":"foundation_university_hospital","aliases":["Lokman Hekim Üniversitesi sağlık kuruluşları"],"channel_status":"procurement_channel_unverified"},
    {"key":"istanbul_aydin","name":"İstanbul Aydın Üniversitesi sağlık kuruluşları","url":"https://www.aydin.edu.tr/","sector":"foundation_university_hospital","aliases":["İstanbul Aydın Üniversitesi"],"channel_status":"procurement_channel_unverified"},
    {"key":"okan_university","name":"İstanbul Okan Üniversitesi Hastanesi","url":"https://www.okan.edu.tr/","sector":"foundation_university_hospital","aliases":["Okan Üniversitesi sağlık uygulama ve araştırma merkezi"],"channel_status":"procurement_channel_unverified"},
    {"key":"maltepe_university","name":"Maltepe Üniversitesi Hastanesi","url":"https://www.maltepe.edu.tr/","sector":"foundation_university_hospital","aliases":["Maltepe Üniversitesi Tıp Fakültesi Hastanesi"],"channel_status":"procurement_channel_unverified"},
    {"key":"nny_university","name":"Nuh Naci Yazgan Üniversitesi sağlık birimleri","url":"https://nny.edu.tr/","sector":"foundation_university_hospital","aliases":["Nuh Naci Yazgan Üniversitesi"],"channel_status":"procurement_channel_unverified"},
    {"key":"tobb_etu","name":"TOBB ETÜ sağlık birimleri","url":"https://www.etu.edu.tr/","sector":"foundation_university_hospital","aliases":["TOBB Ekonomi ve Teknoloji Üniversitesi"],"channel_status":"procurement_channel_unverified"},
    {"key":"ufuk_university","name":"Ufuk Üniversitesi Dr. Rıdvan Ege Hastanesi","url":"https://www.ufuk.edu.tr/","sector":"foundation_university_hospital","aliases":["Ufuk Üniversitesi Hastanesi"],"channel_status":"procurement_channel_unverified"},
    {"key":"kto_karatay","name":"KTO Karatay Üniversitesi sağlık birimleri","url":"https://www.karatay.edu.tr/","sector":"foundation_university_hospital","aliases":["KTO Karatay Üniversitesi"],"channel_status":"procurement_channel_unverified"},
    {"key":"demiroglu_bilim","name":"Demiroğlu Bilim Üniversitesi sağlık birimleri","url":"https://www.bilim.edu.tr/","sector":"foundation_university_hospital","aliases":["Demiroğlu Bilim Üniversitesi"],"channel_status":"procurement_channel_unverified"},
    {"key":"yeniyuzyil_university","name":"İstanbul Yeni Yüzyıl Üniversitesi Gaziosmanpaşa Hastanesi","url":"https://www.yeniyuzyil.edu.tr/","procurement_url":"https://ihale.yeniyuzyil.edu.tr/","sector":"foundation_university_hospital","aliases":["İstanbul Yeni Yüzyıl Üniversitesi","Yeni Yüzyıl Üniversitesi","Gaziosmanpaşa Hastanesi"],"channel_status":"public_page_verified"},
    {"key":"tinaztepe_university","name":"İzmir Tınaztepe Üniversitesi Hastaneleri","url":"https://tinaztepe.edu.tr/","procurement_url":"https://tinaztepe.edu.tr/satin-alma-ve-ambar-birimi","sector":"foundation_university_hospital","aliases":["İzmir Tınaztepe Üniversitesi","Tınaztepe Üniversitesi Hastanesi","Tınaztepe Sağlık Grubu"],"channel_status":"public_page_verified"},
    {"key":"atlas_university","name":"İstanbul Atlas Üniversitesi Hastaneleri","url":"https://www.atlas.edu.tr/","procurement_url":"https://www.atlas.edu.tr/genel-sekreterlik-ve-idari-birimler","sector":"foundation_university_hospital","aliases":["İstanbul Atlas Üniversitesi","Atlas Üniversitesi","Atlas Üniversitesi Hastanesi"],"channel_status":"procurement_channel_unverified"},

]

SEARCH_TERMS = [
    "OCT", "OCT-A", "optik biyometri", "fako", "fako cihazı", "fako sarf",
    "kornea topografisi", "YAG lazer", "SLT lazer", "fundus kamera",
    "oftalmik mikroskop", "tonometre", "görme alanı", "refraktometre",
    "oftalmik muayene ünitesi", "göz cerrahisi sarf", "medikal cihaz",
    "tıbbi cihaz", "satın alma", "tedarikçi", "teklif",
]
def all_private_targets():
    return EYE_SPECIALIST_TARGETS + PRIVATE_HOSPITAL_GROUPS + FOUNDATION_HOSPITAL_TARGETS

def build_private_search_plan():
    """Return metadata-only queries; no live site requests or purchase claims."""
    return [
        {
            "target": target["name"],
            "target_url": target["url"],
            "procurement_url": target.get("procurement_url"),
            "sector": target["sector"],
            "channel_status": target["channel_status"],
            "queries": ([f'"{target["name"]}" "{term}"' for term in SEARCH_TERMS] + [f'"{alias}" "satın alma"' for alias in target.get("aliases", [])]),
            "verification": "verify_at_original_publisher",
            "live_search_enabled": False,
        }
        for target in all_private_targets()
    ]
