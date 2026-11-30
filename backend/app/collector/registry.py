"""Source registry model; all entries remain disabled until adapters are reviewed."""
from dataclasses import dataclass

@dataclass(frozen=True)
class SourceDefinition:
    key: str
    name: str
    source_group: str
    url: str
    official: bool = True
    enabled: bool = False
    notes: str = ""
    public_access_status: str = "not_verified"
    adapter_kind: str = "none"

# Planning and runner registry. Metadata only: no network access occurs from this list.
SOURCES = [
    SourceDefinition("ekap", "EKAP", "national", "https://ekap.kik.gov.tr/ekap/ilan/bultenindirme.aspx", notes="Official public procurement bulletin; live smoke probe failed 2026-11-28, so other sources remain the fallback."),
    SourceDefinition("kik", "Kamu İhale Kurumu", "national", "https://www.ihale.gov.tr/", notes="KİK official information portal"),
    SourceDefinition("dmo", "Devlet Malzeme Ofisi", "national", "https://www.dmo.gov.tr/Ihale/Liste?type=1", notes="Public official listing; live HTML scan passed 2026-11-28, but that run screened no ophthalmology candidates.", public_access_status="verified", adapter_kind="official_html"),
    SourceDefinition("khgm_central", "Sağlık Bakanlığı Kamu Hastaneleri Genel Müdürlüğü", "agency", "https://khgm.saglik.gov.tr/", notes="Central procurement and hospital purchasing announcements; source discovery entry point."),
    SourceDefinition("khgm_central_notices", "KHGM Merkezi Satın Alma İhale Duyuruları", "agency", "https://khgm.saglik.gov.tr/TR-119527/ihale-duyurulari.html", notes="Dedicated official central purchasing page; live HTML scan passed 2026-11-28 and screened one relevant notice.", public_access_status="verified", adapter_kind="official_html"),
    SourceDefinition("khgm_supply", "KHGM Tedarik Yöntemleri ve Satın Alma Daire Başkanlığı", "agency", "https://khgmsatinalmadb.saglik.gov.tr/", notes="Separate procurement portal; live smoke could not configure the adapter on 2026-11-28, so no request was made."),
    SourceDefinition("deu_hospital_purchase", "Dokuz Eylül Üniversitesi Hastane Satın Alma", "university_hospital", "https://hastane.deu.edu.tr/index.php/ihaleler.html", notes="Official DEU tender index discovered on the newer host; previous hastane2.deu.edu.tr scan returned an error; adapter and current scan remain unverified."),
    SourceDefinition("uludag_esatinalma", "Bursa Uludağ Üniversitesi Hastanesi e-Satın Alma", "university_hospital", "https://hastarandevu.uludag.edu.tr/HbysWeb/ESatinAlma/DetayliArama.aspx", notes="Official interactive e-purchasing portal discovered; review terms and form behavior before implementing adapter."),
    SourceDefinition("alanya_hospital_procurement", "Alanya Eğitim ve Araştırma Hastanesi procurement portal", "university_hospital", "https://ihaleportal.antalyasm.gov.tr/IFrames/AlanyaAlKUEAH", notes="Official provincial health portal frame discovered; adapter/scan unverified."),
    SourceDefinition("trakya_university_procurement", "Trakya Üniversitesi Hastane Satın Alma ve İhale Portalı", "university_hospital", "https://ihale.trakya.edu.tr/", notes="Official procurement portal; discovery search surfaced public listings 2026-11-29, direct fetch timed out; catalog-only, adapter/scan unverified."),
    SourceDefinition("istanbul_university_piyasa", "İstanbul Üniversitesi Piyasa Araştırma Bilgi Sistemi", "university_hospital", "https://piyasa.istanbul.edu.tr/index.php", notes="Official public market-research listing; recent medical-material requests surfaced in discovery on 2026-11-29; adapter and scan unverified."),
    SourceDefinition("bezmialem_ihale", "Bezmialem Vakıf Üniversitesi İhale Duyuruları", "foundation_university_hospital", "https://bezmialem.edu.tr/tr/Sayfalar/idari/satinalma-direktorlugu/ihaleler.aspx", notes="Official public tender listing verified 2026-11-29; generic HTML adapter enabled for conservative title/context extraction.", public_access_status="verified", adapter_kind="official_html"),
    SourceDefinition("sivas_cumhuriyet_bap_purchase", "Sivas Cumhuriyet Üniversitesi CÜBAP Satın Alma ve Yaklaşık Maliyet İlanları", "university", "https://cubap.cumhuriyet.edu.tr/satinalma", notes="Public purchase listing verified 2026-11-29; upcoming announcements surfaced. Adapter and live scan remain unverified.", public_access_status="verified", adapter_kind="official_html"),
    SourceDefinition("hacettepe_hospital_purchase", "Hacettepe Üniversitesi Hastaneleri Satın Alma", "university_hospital", "https://www.hastane.hacettepe.edu.tr/satin-alma_132.html", notes="Public page verified 2026-11-29; states hospital procurement is conducted through EKAP, with no separate public tender list.", public_access_status="verified"),
    SourceDefinition("cukurova_university_procurement", "Çukurova Üniversitesi İhale Arşivi", "university", "https://arsiv.cukurova.edu.tr/ihaleler/20260001", notes="Official archive link discovered, but direct fetch returned target_unreachable 2026-11-29; catalog-only.", public_access_status="not_verified"),
    SourceDefinition("pau_hospital_purchase", "Pamukkale Üniversitesi Hastane Satın Alma", "university_hospital", "https://www.pau.edu.tr/ihale/tr", notes="Official hospital purchase listing; live HTML scan passed 2026-11-28, but that run screened no ophthalmology candidates.", public_access_status="verified", adapter_kind="official_html"),
        SourceDefinition("ushas", "USHAŞ Tedarik Yönetim Sistemi", "agency", "https://www.ushas.gov.tr/tedarik-yonetim-sistemi/", notes="Public information and supplier-registration page verified; tender-detail access/registration and adapter remain unverified.", public_access_status="verified"),
    SourceDefinition("kizilay", "Türk Kızılay İhale İlanları", "institution", "https://www.kizilay.org.tr/IhaleIlanlari", notes="Public HTML smoke probe returned 28 links on 2026-11-29; reviewed generic HTML adapter activated for production verification.", public_access_status="verified", adapter_kind="official_html"),
    SourceDefinition("kizilay_logistics", "Kızılay Lojistik İhale Duyuruları", "institution", "https://kizilaylojistik.com.tr/ihale-duyurulari", notes="Separate logistics purchasing announcements"),
    SourceDefinition("tika", "TİKA", "agency", "https://tika.gov.tr/basin-odasi/duyurular/", notes="Duyurular and overseas project procurement; investigate specific tender page/office notices"),
    SourceDefinition("presidency_support", "Cumhurbaşkanlığı Destek Hizmetleri", "agency", "https://www.tccb.gov.tr/", notes="Presidential procurement/support-services announcements; page and tender endpoint verification pending"),
    SourceDefinition("tdt", "Türk Devletleri Teşkilatı", "international", "https://turkicstates.org/", notes="Secretariat procurement/project notices; endpoint verification pending"),
    SourceDefinition("turksoy", "TÜRKSOY", "international", "https://turksoy.org/", notes="Related organization of TDT; procurement notices endpoint review pending"),
    SourceDefinition("turkpa", "TÜRKPA", "international", "https://turkpa.org/", notes="Related parliamentary organization; procurement endpoint review pending"),
    SourceDefinition("turkic_academy", "Türk Akademisi", "international", "https://turkicacademy.org/", notes="TDT-related organization; procurement endpoint review pending"),
    SourceDefinition("turkic_fund", "Türk Yatırım Fonu", "international", "https://turkicfund.org/", notes="TDT-related financing organization; project procurement monitoring pending"),
    SourceDefinition("ilan", "ilan.gov.tr", "national", "https://www.ilan.gov.tr/", notes="Public notice discovery"),
    SourceDefinition("resmigazete", "Resmî Gazete", "national", "https://www.resmigazete.gov.tr/", notes="Legal and institutional notices"),
    SourceDefinition("gtb", "Ticaret Bakanlığı GTB e-İhale", "agency", "https://www.turkiye.gov.tr/gtb-e-ihale", notes="Access/terms review required"),
    SourceDefinition("mke", "MKE e-İhale", "agency", "https://www.turkiye.gov.tr/mke-eihale-8554", notes="Access/terms review required"),
    SourceDefinition("vgm", "Vakıflar Genel Müdürlüğü", "agency", "https://www.vgm.gov.tr/ihaleler", notes="Institutional procurement notices"),
    SourceDefinition("iett", "İETT İhale", "institution", "https://iett.istanbul/tender/index", notes="Institutional notices"),
    SourceDefinition("izmir_esrefpasa", "İzmir Büyükşehir Belediyesi Eşrefpaşa Hastanesi", "municipal_hospital", "https://www.izmir.bel.tr/", notes="Hospital and İzmir BB procurement notices; official portal entry point, URLs to verify"),
    SourceDefinition("ankara_municipal_health", "Ankara Büyükşehir Belediyesi sağlık hizmetleri", "municipal_hospital", "https://www.ankara.bel.tr/", notes="Health-service procurement discovery; confirm hospital unit and official procurement URLs"),
    SourceDefinition("municipal_health_procurement", "Büyükşehir belediyeleri sağlık/medikal alımları", "municipal_hospital", "https://www.ekap.kik.gov.tr/", notes="Search municipal procurement and hospital-related medical supplies across metropolitan municipalities; EKAP source of record"),
    SourceDefinition("ted", "TED", "international", "https://ted.europa.eu/", notes="EU procurement notices; Turkey-relevant opportunities"),
    SourceDefinition("undp", "UNDP Procurement", "international", "https://procurement-notices.undp.org/", notes="International project procurement"),
    SourceDefinition("worldbank", "World Bank Procurement", "international", "https://www.worldbank.org/", notes="Project procurement discovery"),
    SourceDefinition("ebrd", "EBRD Procurement", "international", "https://www.ebrd.com/", notes="Project procurement discovery"),
    SourceDefinition("ihaletara", "İhaleTara", "aggregator", "https://ihaletara.com/", official=False, notes="Discovery aid only; verify at original publisher"),
    SourceDefinition("ihale365", "İhale365", "aggregator", "https://ihale365.com/", official=False, notes="Discovery aid only; verify at original publisher"),
    SourceDefinition("mlp_care_ihale", "MLP Care Tedarik İhale Duyuruları", "private_hospital_group", "https://tedarik.mlpcare.com/tender-announcements", notes="Medical Park’s official page links to this endpoint; direct public fetch timed out on 2026-11-29. Catalog only; accessibility review required before activation."),
    SourceDefinition("yeniyuzyil_eihale", "İstanbul Yeni Yüzyıl Üniversitesi E-İhale", "foundation_university_hospital", "https://ihale.yeniyuzyil.edu.tr/", notes="Public notice list fetched and verified 2026-11-29; generic HTML adapter enabled for conservative title/context extraction; document access may require login.", public_access_status="verified", adapter_kind="official_html"),
    SourceDefinition("tinaztepe_purchase", "İzmir Tınaztepe Üniversitesi Satın Alma ve Ambar Birimi", "foundation_university_hospital", "https://tinaztepe.edu.tr/satin-alma-ve-ambar-birimi", notes="Official purchase-unit page and a public notice page fetched 2026-11-29; no adapter or scan.", public_access_status="verified"),
    SourceDefinition("atlas_purchase", "İstanbul Atlas Üniversitesi Satın Alma Duyuruları", "foundation_university_hospital", "https://www.atlas.edu.tr/genel-sekreterlik-ve-idari-birimler", notes="Search discovery linked to purchasing announcements; direct page timed out 2026-11-29; public access remains unverified."),

    SourceDefinition("afsu_hospital_purchase", "Afyonkarahisar Sağlık Bilimleri Üniversitesi Hastanesi Satın Alma ve Doğrudan Temin", "university_hospital", "https://hastane.afsu.edu.tr/ihale/", notes="Official public İhale Arşivi and Doğrudan Temin Arşivi; recent 2026 listings are visible and an ophthalmology lens purchase form was found in the archive. Adapter/scan not implemented or verified.", public_access_status="verified"),
    SourceDefinition("mersin_university_hospital_purchase", "Mersin Üniversitesi Hastanesi Kurumsal Satın Alma İlanları", "university_hospital", "https://hastane.mersin.edu.tr/tr/", notes="Official hospital page exposes Kurumsal Satın Alma İlanları; sample public procurement PDF for Göz Hastalıkları/Cataract was found in the procurement_announcements folder. Listing adapter not implemented.", public_access_status="verified"),
    SourceDefinition("firat_hospital_purchase", "Fırat Üniversitesi Hastanesi Döner Sermaye Satın Alma ve İhale Birimi", "university_hospital", "https://donersermy.firat.edu.tr/satinalma.aspx", notes="Official unit page confirms separate hospital procurement, tender and direct procurement units; public eye-department direct purchase documents exist in the archive, but the listing page probe timed out. Catalog-only.", public_access_status="not_verified"),
    SourceDefinition("medipol_university_procurement", "İstanbul Medipol Üniversitesi İhale ve Tedarik Yönetim Ofisi", "foundation_university_hospital", "https://www.medipol.edu.tr/duyurular", notes="Official university tender announcements include medical-equipment acquisitions and identify the İhale ve Tedarik Yönetim Ofisi; a stable procurement listing endpoint and adapter remain unverified.", public_access_status="not_verified"),
    SourceDefinition("acibadem_university_purchase", "Acıbadem Mehmet Ali Aydınlar Üniversitesi Satın Alma", "foundation_university_hospital", "https://www.acibadem.edu.tr/duyurular/2025-02-biyomedikal-cihaz-mal-alimi-ihalesi", notes="Official public tender announcement for biomedical device procurement; announcement archive/index and adapter behavior remain unverified.", public_access_status="verified"),
    SourceDefinition("medicalzone", "MedicalZone Tıbbi İhale ve Tedarik Platformu", "aggregator", "https://medicalzone.com.tr/", official=False, notes="Public platform landing page advertises medical/dental procurement requests; institution identities and detailed tender listings are gated behind registration. Discovery aid only; verify notices at the original publisher.", public_access_status="verified"),
    SourceDefinition("koc_university_hospital_procurement", "Koç Üniversitesi Hastanesi Online İhale Platformu", "foundation_university_hospital", "https://ois.kuh.ku.edu.tr/", notes="Public online tender portal with active and archived notices; current medical-gas procurement notices surfaced in public discovery. Adapter not implemented.", public_access_status="verified"),
    SourceDefinition("ankara_municipal_purchase", "Ankara Büyükşehir Belediyesi İhale İlanları", "municipal_hospital", "https://www.ankara.bel.tr/ihaleler", notes="Official public tender listing verified 2026-11-30; medical/ophthalmology relevance is item-level and adapter not implemented.", public_access_status="verified"),
    SourceDefinition("kahramanmaras_municipal_purchase", "Kahramanmaraş Büyükşehir Belediyesi İhale İlanları", "municipal_hospital", "https://kahramanmaras.bel.tr/ihale-ilanlari", notes="Official public tender listing with current dated notices verified 2026-11-30; item-level medical relevance and adapter not implemented.", public_access_status="verified"),
    SourceDefinition("kizilay_supplier_portal", "Türk Kızılay Tedarikçi Portalı", "institution", "http://tedarikciportali.kizilay.org.tr/", notes="Official Kızılay notice pages link this e-tender portal; direct public access and adapter not verified.", public_access_status="not_verified"),
    SourceDefinition("saglikbank", "Sağlıkbank SABSİS Tıbbi İhale Takip", "aggregator", "https://www.saglikbank.com/Home.aspx", official=False, notes="Public landing page advertises health-only purchasing notice aggregation and search; third-party discovery aid, verify original issuer before relying on any notice.", public_access_status="verified"),
    SourceDefinition("bursa_municipal_purchase", "Bursa Büyükşehir Belediyesi İhale İlanları", "municipal_hospital", "https://www.bursa.bel.tr/ihale", notes="Official public live tender listing verified 2026-11-30; current listings visible. Item-level ophthalmology relevance and adapter not implemented.", public_access_status="verified"),
    SourceDefinition("mersin_municipal_purchase", "Mersin Büyükşehir Belediyesi Güncel İhaleler", "municipal_hospital", "https://www.mersin.bel.tr/ihaleler", notes="Official public current tender and archive index verified 2026-11-30. Medical/ophthalmology relevance and adapter not implemented.", public_access_status="verified"),
]


def list_sources(group: str | None = None):
    return [s for s in SOURCES if group is None or s.source_group == group]

def get_source(key: str):
    return next((source for source in SOURCES if source.key == key), None)
