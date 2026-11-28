"""Private-sector ophthalmology procurement target inventory.

Targets are organization-level discovery entries only. Their procurement channels are
not assumed public or verified; a source must be reviewed before live activation.
"""
EYE_SPECIALIST_TARGETS = [
    {"key":"dunyagoz","name":"Dünyagöz Hastaneler Grubu","url":"https://www.dunyagoz.com/tr","sector":"private_eye_hospital","channel_status":"procurement_channel_unverified"},
    {"key":"venividi","name":"Veni Vidi Göz","url":"https://venividigoz.com/","sector":"private_eye_hospital","channel_status":"procurement_channel_unverified"},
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
]

SEARCH_TERMS = [
    "OCT", "OCT-A", "optik biyometri", "fako", "fako cihazı", "fako sarf",
    "kornea topografisi", "YAG lazer", "SLT lazer", "fundus kamera",
    "oftalmik mikroskop", "tonometre", "görme alanı", "refraktometre",
    "oftalmik muayene ünitesi", "göz cerrahisi sarf", "medikal cihaz",
    "tıbbi cihaz", "satın alma", "tedarikçi", "teklif",
]

def all_private_targets():
    return EYE_SPECIALIST_TARGETS + PRIVATE_HOSPITAL_GROUPS

def build_private_search_plan():
    """Return metadata-only queries; no live site requests or purchase claims."""
    return [
        {
            "target": target["name"],
            "target_url": target["url"],
            "sector": target["sector"],
            "channel_status": target["channel_status"],
            "queries": [f'"{target["name"]}" "{term}"' for term in SEARCH_TERMS],
            "verification": "verify_at_original_publisher",
            "live_search_enabled": False,
        }
        for target in all_private_targets()
    ]
