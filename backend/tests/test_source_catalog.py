from app.collector.source_catalog import SOURCES, AGGREGATORS
from app.collector.registry import list_sources
from scripts.probe_gazi_ihsis import validate_listing

def test_discovery_catalog_includes_requested_agencies_and_kizilay():
    by_key = {source.key: source for source in SOURCES}
    assert {"ushas", "kizilay", "tika", "presidency_support"} <= by_key.keys()
    assert all(by_key[key].official for key in ("ushas", "kizilay", "tika", "presidency_support"))
    assert by_key["kizilay"].url == "https://www.kizilay.org.tr/IhaleIlanlari"

def test_discovery_catalog_adds_verified_university_hospital_portal_targets():
    by_key = {source.key: source for source in SOURCES}
    targets = {"deu_hospital_purchase", "uludag_esatinalma", "alanya_hospital_procurement"}
    assert targets <= by_key.keys()
    assert all(by_key[key].official for key in targets)
    assert by_key["deu_hospital_purchase"].url == "https://hastane.deu.edu.tr/index.php/ihaleler.html"
    assert by_key["uludag_esatinalma"].url == "https://hastarandevu.uludag.edu.tr/HbysWeb/ESatinAlma/DetayliArama.aspx"
    assert by_key["alanya_hospital_procurement"].url == "https://ihaleportal.antalyasm.gov.tr/IFrames/AlanyaAlKUEAH"
    assert all(by_key[key].notes for key in targets)
    registry = {source.key: source for source in list_sources()}
    assert targets <= registry.keys()
    assert all(registry[key].enabled is False for key in targets)

def test_discovery_aggregators_are_non_official():
    assert all(source.official is False for source in AGGREGATORS)


def test_trakya_university_portal_is_catalog_only():
    by_key = {source.key: source for source in SOURCES}
    key = "trakya_university_procurement"
    assert key in by_key
    assert by_key[key].official is True
    assert by_key[key].url == "https://ihale.trakya.edu.tr/"
    registry = {source.key: source for source in list_sources()}
    assert key in registry
    assert registry[key].enabled is False
    assert "timed out" in registry[key].notes

def test_researched_university_and_foundation_sources_are_catalogued():
    keys = {"bezmialem_ihale", "sivas_cumhuriyet_bap_purchase", "hacettepe_hospital_purchase", "cukurova_university_procurement"}
    by_key = {source.key: source for source in SOURCES}
    assert keys <= by_key.keys()
    assert all(by_key[key].official is True and by_key[key].notes for key in keys)
    registry = {source.key: source for source in list_sources()}
    assert keys <= registry.keys()
    assert all(registry[key].enabled is False for key in keys)


def test_new_foundation_procurement_channels_are_catalogued_but_disabled():
    keys={"yeniyuzyil_eihale","tinaztepe_purchase","atlas_purchase"}
    by_key={source.key:source for source in SOURCES}
    assert keys <= by_key.keys()
    assert by_key["yeniyuzyil_eihale"].url == "https://ihale.yeniyuzyil.edu.tr/"
    assert by_key["tinaztepe_purchase"].url == "https://tinaztepe.edu.tr/satin-alma-ve-ambar-birimi"
    assert by_key["atlas_purchase"].url == "https://www.atlas.edu.tr/genel-sekreterlik-ve-idari-birimler"
    registry={source.key:source for source in list_sources()}
    assert keys <= registry.keys()
    assert registry["yeniyuzyil_eihale"].public_access_status == "verified"
    assert registry["tinaztepe_purchase"].public_access_status == "verified"
    assert registry["atlas_purchase"].public_access_status == "not_verified"
    assert all(registry[key].enabled is False for key in keys)
    assert registry["yeniyuzyil_eihale"].adapter_kind == "official_html"
    assert registry["tinaztepe_purchase"].adapter_kind == "none"
    assert registry["atlas_purchase"].adapter_kind == "none"


def test_baskent_purchase_portal_is_catalogued_official_and_disabled():
    key = "baskent_university_procurement"
    by_key = {source.key: source for source in SOURCES}
    registry = {source.key: source for source in list_sources()}
    assert key in by_key and by_key[key].official is True
    assert by_key[key].url == "https://satinalma.baskent.edu.tr/kw/"
    assert key in registry
    assert registry[key].public_access_status == "verified"
    assert registry[key].enabled is False
    assert registry[key].adapter_kind == "none"


def test_okan_and_yeditepe_hospital_procurement_sources_are_official_catalogued():
    keys = ("okan_university_hospital_procurement", "yeditepe_university_hospital_procurement")
    by_key = {source.key: source for source in SOURCES}
    registry = {source.key: source for source in list_sources()}
    assert all(key in by_key and by_key[key].official is True for key in keys)
    assert by_key[keys[0]].url == "https://www.okan.edu.tr/ihale/"
    assert by_key[keys[1]].url == "https://yeditepe.edu.tr/tr/ihale-duyurulari"
    assert all(key in registry and registry[key].enabled is False for key in keys)
    assert all(registry[key].adapter_kind == "none" for key in keys)


def test_ksu_hospital_purchase_listing_is_official_catalogued_and_disabled():
    key = "ksu_hospital_purchase"
    by_key = {source.key: source for source in SOURCES}
    registry = {source.key: source for source in list_sources()}
    assert key in by_key and by_key[key].official is True
    assert by_key[key].url == "https://hastane.ksu.edu.tr/satinalma-ilanlar/"
    assert key in registry
    assert registry[key].public_access_status == "verified"
    assert registry[key].enabled is False
    assert registry[key].adapter_kind == "none"

def test_kizilay_logistics_is_in_the_official_discovery_catalog():
    by_key = {source.key: source for source in SOURCES}
    source = by_key["kizilay_logistics"]
    assert source.official is True
    assert source.url == "https://kizilaylojistik.com.tr/ihale-duyurulari"

def test_5ocak_hospital_purchase_listing_is_in_official_discovery_catalog():
    by_key = {source.key: source for source in SOURCES}
    source = by_key["adan_5ocak_hospital_purchase"]
    assert source.official is True
    assert source.url == "https://5ocakdh.saglik.gov.tr/TR-1054227/satin-alma.html"


def test_ktu_purchase_listing_is_official_and_catalogued_without_adapter():
    source = {item.key: item for item in SOURCES}["ktu_purchase_system"]
    registry = {item.key: item for item in list_sources()}["ktu_purchase_system"]
    assert source.official is True
    assert source.url == "https://online.ktu.edu.tr/ilanListesi.aspx"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_kilis_state_hospital_purchase_is_official_and_catalogued_without_adapter():
    source = {item.key: item for item in SOURCES}["kilis_state_hospital_purchase"]
    registry = {item.key: item for item in list_sources()}["kilis_state_hospital_purchase"]
    assert source.official is True
    assert source.url == "https://kilisism.saglik.gov.tr/TR-39787/dogrudan-temin.html"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_mersin_university_hospital_purchase_is_catalogued_without_adapter():
    source = {item.key: item for item in SOURCES}["mersin_university_hospital_purchase"]
    registry = {item.key: item for item in list_sources()}["mersin_university_hospital_purchase"]
    assert source.official is True
    assert source.url == registry.url == "https://hastane.mersin.edu.tr/tr/"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_konya_city_hospital_purchase_is_catalogued_without_adapter_or_public_listing_claim():
    source = {item.key: item for item in SOURCES}["konya_city_hospital_purchase"]
    registry = {item.key: item for item in list_sources()}["konya_city_hospital_purchase"]
    assert source.official is True
    assert source.url == registry.url == "https://konyasehir.saglik.gov.tr/TR-760559/ihale-amp-dogrudan-temin-ilanlari.html"
    assert registry.public_access_status == "not_verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False

def test_ankara_bilkent_purchase_listing_is_public_verified_catalog_only():
    key = "ankara_bilkent_city_hospital_purchase"
    by_key = {source.key: source for source in SOURCES}
    registry = {source.key: source for source in list_sources()}
    assert key in by_key and by_key[key].official is True
    assert by_key[key].url == "https://ankarasehir.saglik.gov.tr/TR-408391/dogrudan-temin-ilanlari.html"
    assert key in registry
    assert registry[key].public_access_status == "verified"
    assert registry[key].adapter_kind == "none"
    assert registry[key].enabled is False


def test_ankara_etlik_city_hospital_is_public_verified_catalog_only():
    key = "ankara_etlik_city_hospital_purchase"
    by_key = {source.key: source for source in SOURCES}
    registry = {source.key: source for source in list_sources()}
    assert key in by_key and by_key[key].official is True
    assert by_key[key].url == "https://etliksehir.saglik.gov.tr/TR-870251/ihale-birimi-ilanlari.html"
    assert key in registry
    assert registry[key].public_access_status == "verified"
    assert registry[key].adapter_kind == "none"
    assert registry[key].enabled is False



def test_erciyes_inonu_sources_are_catalogued_without_adapters():
    keys = {source.key: source for source in SOURCES}
    registry = {source.key: source for source in list_sources()}
    assert keys["erciyes_hospital_dsim_purchase"].official is True
    assert keys["erciyes_hospital_dsim_purchase"].url == "https://erudsim.erciyes.edu.tr/"
    assert registry["erciyes_hospital_dsim_purchase"].public_access_status == "verified"
    assert registry["erciyes_hospital_dsim_purchase"].adapter_kind == "none"
    assert registry["erciyes_hospital_dsim_purchase"].enabled is False
    assert keys["inonu_hospital_purchase"].official is True
    assert keys["inonu_hospital_purchase"].url == "https://www.inonu.edu.tr/ihale"
    assert registry["inonu_hospital_purchase"].public_access_status == "not_verified"
    assert registry["inonu_hospital_purchase"].adapter_kind == "none"
    assert registry["inonu_hospital_purchase"].enabled is False



def test_toros_state_hospital_purchase_source_is_official_catalogued_and_disabled():
    key = "toros_state_hospital_purchase"
    by_key = {source.key: source for source in SOURCES}
    registry = {source.key: source for source in list_sources()}
    assert key in by_key and by_key[key].official is True
    assert by_key[key].url == "https://torosdh.saglik.gov.tr/TR-921441/satin-alma.html"
    assert key in registry
    assert registry[key].public_access_status == "verified"
    assert registry[key].adapter_kind == "none"
    assert registry[key].enabled is False

def test_december_1_catalog_only_candidates_are_in_source_catalog():
    keys = {source.key: source for source in SOURCES}
    registry = {source.key: source for source in list_sources()}
    expected = {
        "yenimahalle_eah_purchase": "https://yenimahalleeah.saglik.gov.tr/TR-395872/satin-alma.html",
        "erzin_state_hospital_purchase": "https://erzindh.saglik.gov.tr/TR-608304/dogrudan-temin.html",
        "cankiri_state_hospital_purchase": "https://cankiridh.saglik.gov.tr/TR-437637/dogrudan-temin-22-f.html",
    }
    assert set(expected) <= keys.keys()
    assert set(expected) <= registry.keys()
    for key, url in expected.items():
        assert keys[key].official is True
        assert keys[key].url == url
        assert registry[key].public_access_status == "not_verified"
        assert registry[key].adapter_kind == "none"
        assert registry[key].enabled is False

def test_december_1_ufuk_amasya_konya_numune_sources_are_official_catalog_entries():
    expected = {
        "ufuk_university_purchase": "https://www.ufuk.edu.tr/home/duyurular/satin-alma-ve-ihale-mudurlugu-duyurulari",
        "amasya_university_purchase": "https://imidb.amasya.edu.tr/",
        "konya_numune_hospital_purchase": "https://konyanumumedh.saglik.gov.tr/TR-1516824/dogrudan-temin-ilanlari.html",
    }
    keys = {source.key: source for source in SOURCES}
    registry = {source.key: source for source in list_sources()}
    assert set(expected) <= keys.keys()
    assert set(expected) <= registry.keys()
    for key, url in expected.items():
        assert keys[key].official is True
        assert keys[key].url == url
        assert registry[key].adapter_kind == "none"
        assert registry[key].enabled is False


def test_december_1_cinar_sarkoy_balikesir_sources_are_official_catalog_entries():
    expected = {
        "cinar_state_hospital_purchase": "https://cinardh.saglik.gov.tr/TR-1274644/dogrudan-temin-alimlar.html",
        "sarkoy_state_hospital_purchase": "https://sarkoydh.saglik.gov.tr/TR-1632753/dogrudan-temin.html",
        "balikesir_ism_direct_purchase": "https://balikesirism.saglik.gov.tr/TR-109482/dogrudan-temin.html",
        "balikesir_university_hospital_purchase": "https://hbys1.balikesir.edu.tr/MiaMedPortal/",
    }
    keys = {source.key: source for source in SOURCES}
    registry = {source.key: source for source in list_sources()}
    assert set(expected) <= keys.keys()
    assert set(expected) <= registry.keys()
    for key, url in expected.items():
        assert keys[key].official is True
        assert keys[key].url == url
        assert registry[key].url == url
        assert registry[key].enabled is False
        assert registry[key].adapter_kind == "none"


def test_firat_hospital_purchase_is_official_catalog_only():
    source = {s.key: s for s in SOURCES}["firat_hospital_purchase"]
    registry = {s.key: s for s in list_sources()}["firat_hospital_purchase"]
    assert source.official is True
    assert source.url == "https://donersermy.firat.edu.tr/satinalma.aspx"
    assert registry.public_access_status == "not_verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_afsu_hospital_purchase_is_catalogued_without_adapter():
    source = {s.key: s for s in SOURCES}["afsu_hospital_purchase"]
    registry = {s.key: s for s in list_sources()}["afsu_hospital_purchase"]
    assert source.official is True
    assert source.url == "https://hastane.afsu.edu.tr/ihale/"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False

def test_comu_hospital_e_satinalma_source_is_catalogued_and_disabled():
    key = "comu_hospital_purchase"
    source = {s.key: s for s in SOURCES}[key]
    registry = {s.key: s for s in list_sources()}[key]
    assert source.official is True
    assert source.url == "https://onlinehastane.comu.edu.tr/HbysWeb/ESatinAlma/Ihaleler.aspx"
    assert registry.public_access_status == "not_verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False

def test_dr_ersin_arslan_eah_source_catalogued_without_adapter():
    key = "dr_ersin_arslan_eah_purchase"
    source = {s.key: s for s in SOURCES}[key]
    registry = {s.key: s for s in list_sources()}[key]
    assert source.official is True
    assert source.url == "https://drersinarslaneah.saglik.gov.tr/TR-632421/satin-alma.html"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False



def test_adana_city_hospital_is_catalogued_without_adapter():
    key = "adana_city_hospital_purchase"
    source = {s.key: s for s in SOURCES}[key]
    registry = {s.key: s for s in list_sources()}[key]
    assert source.official is True
    assert source.url == "https://adanasehir.saglik.gov.tr/TR%2C46187/satinalma.html"
    assert registry.public_access_status == "not_verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_seyhan_state_hospital_purchase_catalogued_without_adapter():
    key = "seyhan_state_hospital_purchase"
    source = {s.key: s for s in SOURCES}[key]
    registry = {s.key: s for s in list_sources()}[key]
    assert source.official is True
    assert source.url == "https://seyhandh.saglik.gov.tr/TR-345048/dogrudan-temin--satin-alma.html"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False



def test_yuregir_hospital_purchase_catalogued_without_adapter():
    key = "yuregir_hospital_purchase"
    source = {s.key: s for s in SOURCES}[key]
    registry = {s.key: s for s in list_sources()}[key]
    assert source.official is True
    assert source.url == "https://yuregirdh.saglik.gov.tr/TR-1580608/dogrudan-temin-ilanlar.html"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_bozok_hospital_purchase_source_catalogued_without_adapter():
    key = "bozok_hospital_purchase"
    source = {s.key: s for s in SOURCES}[key]
    registry = {s.key: s for s in list_sources()}[key]
    assert source.official is True
    assert source.url == "https://hastane.bozok.edu.tr/"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_gazi_hospital_source_catalogued_without_adapter():
    key = "gazi_hospital_purchase"
    source = {s.key: s for s in SOURCES}[key]
    registry = {s.key: s for s in list_sources()}[key]
    assert source.official is True
    assert source.url == "https://ihale.gazi.edu.tr/Public/Index"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_akdeniz_hospital_source_catalogued_without_adapter():
    key = "akdeniz_hospital_procurement"
    source = {s.key: s for s in SOURCES}[key]
    registry = {s.key: s for s in list_sources()}[key]
    assert source.official is True
    assert source.url == "https://hastanelab.akdeniz.edu.tr/HbysWeb/ESatinalma/Ihaleler.aspx"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_medipol_hospital_source_catalogued_without_adapter():
    key = "medipol_university_procurement"
    source = {s.key: s for s in SOURCES}[key]
    registry = {s.key: s for s in list_sources()}[key]
    assert source.official is True
    assert source.url == "https://www.medipol.edu.tr/universite/ihaleler"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_cukurova_state_hospital_2026_current_feed_catalog_only():
    key = "cukurova_state_hospital_purchase_2026"
    source = {s.key: s for s in SOURCES}[key]
    registry = {s.key: s for s in list_sources()}[key]
    assert source.official is True
    assert source.url == "https://cukurovadh.saglik.gov.tr/TR-1479432/diger-dogrudan-temin-alimlar-2026.html"
    assert registry.public_access_status == "not_verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_gazi_ihsis_procurement_portal_is_verified_but_disabled():
    key = "gazi_ihsis_procurement"
    source = {s.key: s for s in SOURCES}[key]
    registry = {s.key: s for s in list_sources()}[key]
    assert source.official is True
    assert source.url == "https://ihsis.gazi.edu.tr/"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False

def test_kirsehir_eah_site_tree_candidate_is_catalog_only_and_disabled():
    key = "kirsehir_eah_purchase"
    source = {s.key: s for s in SOURCES}[key]
    registry = {s.key: s for s in list_sources()}[key]
    assert source.official is True
    assert source.url == "https://kirsehireah.saglik.gov.tr/siteagaci"
    assert registry.public_access_status == "not_verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False

def test_dr_ekrem_tok_hospital_purchase_is_reconciled_into_catalog_without_adapter():
    key = "dr_ekrem_tok_purchase"
    source = {s.key: s for s in SOURCES}[key]
    registry = {s.key: s for s in list_sources()}[key]
    assert source.official is True
    assert source.url == "https://ekremtokrsh.saglik.gov.tr/TR-402815/dogrudan-temin-ilanlari.html"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False

def test_burhaniye_open_tenders_are_catalog_only_and_separate_from_ekap_direct_purchase():
    key = "burhaniye_state_hospital_open_tenders"
    source = {s.key: s for s in SOURCES}[key]
    registry = {s.key: s for s in list_sources()}[key]
    assert source.official is True
    assert source.url == "https://burhaniyedh.saglik.gov.tr/TR-1292487/acik-ihaleler.html"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False
    assert "EKAP" in registry.notes


def test_batman_iluh_purchase_is_catalogued_without_adapter():
    key = "batman_iluh_dh_purchase"
    source = {s.key: s for s in SOURCES}[key]
    registry = {s.key: s for s in list_sources()}[key]
    assert source.official is True
    assert source.url == registry.url == "https://batmaniluhdh.saglik.gov.tr/TR-8412/dogrudan-temin.html"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_selcuk_university_hospital_tender_index_is_catalogued_but_unverified():
    key = "selcuk_university_hospital_purchase"
    source = {item.key: item for item in SOURCES}[key]
    registry = {item.key: item for item in list_sources()}[key]
    assert source.official is True
    assert source.url == registry.url == "https://hastane.selcuk.edu.tr/ihaleler"
    assert registry.public_access_status == "not_verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_kapakli_state_hospital_page_is_catalogued_but_not_feed_verified():
    key = "kapakli_state_hospital_purchase"
    source = {item.key: item for item in SOURCES}[key]
    registry = {item.key: item for item in list_sources()}[key]
    assert source.official is True
    assert source.url == registry.url == "https://kapaklidh.saglik.gov.tr/TR-481452/dogrudan-temin-ve-ihaleler.html"
    assert registry.public_access_status == "not_verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_gazi_ihsis_public_listing_is_verified_but_not_enabled():
    key = "gazi_ihsis_procurement"
    source = {item.key: item for item in SOURCES}[key]
    registry = {item.key: item for item in list_sources()}[key]
    assert source.official is True
    assert source.url == registry.url == "https://ihsis.gazi.edu.tr/"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_gazi_ihsis_probe_recognizes_dated_eye_clinic_listing():
    html = """<html><title>İhale İlan Sayfası</title><body>
    İlan Dosyası Şartname Dosyası Göz Poliklinik Ameliyathanesi
    İhale/İlan No: 2026/16527
    </body></html>"""
    markers = validate_listing(html)
    assert "2026/16527" in markers["notices"]
    assert markers["eye"]


def test_cerkezkoy_hospital_2026_eye_procurement_index_is_catalogued():
    key = "cerkezkoy_hospital_purchase"
    source = {item.key: item for item in SOURCES}[key]
    registry = {item.key: item for item in list_sources()}[key]
    assert source.official is True
    assert source.url == registry.url == "https://cerkezkoydh.saglik.gov.tr/siteagaci"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False



def test_ikcu_university_purchase_is_official_public_verified_and_disabled():
    key = "ikcu_university_purchase"
    source = {item.key: item for item in SOURCES}[key]
    registry = {item.key: item for item in list_sources()}[key]
    assert source.official is True
    assert source.url == registry.url == "https://imidb.ikcu.edu.tr/S/21847/satin-alma-ilanlari"
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False


def test_ikcu_university_target_is_reconciled_in_procurement_inventory():
    import csv
    from pathlib import Path

    inventory = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with inventory.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    matches = [row for row in rows if row["target_id"] == "ikcu_university"]
    assert len(matches) == 1
    assert matches[0]["registry_status"] == "source_catalogued"
    assert matches[0]["registry_key"] == "ikcu_university_purchase"
