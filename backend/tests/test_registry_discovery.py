import csv
from app.collector.registry import list_sources
from app.collector.source_coverage import report_group_for


def test_new_university_hospital_discovery_sources_are_categorized():
    sources = {source.key: source for source in list_sources()}
    verified_keys = {
        "gazi_hospital_purchase",
        "esogu_hospital_purchase",
        "ankara_tipsarf_procurement",
        "ankara_university_procurement",
    }
    for key in verified_keys:
        assert key in sources
        assert sources[key].public_access_status == "verified"
        assert report_group_for(sources[key]) == "public_hospital_sources"

    erciyes = sources["erciyes_hospital_purchase"]
    assert erciyes.public_access_status == "not_verified"
    assert report_group_for(erciyes) == "public_hospital_sources"


from pathlib import Path
from scripts.coverage_kpi_report import benchmark_metrics, target_inventory_metrics


def test_initial_gazi_source_coverage_benchmark_records_eight_misses():
    path = Path(__file__).resolve().parents[1] / "data" / "notice_recall_benchmark.csv"
    metrics = benchmark_metrics(path)
    assert metrics["reviewed_records"] == 8
    assert metrics["capture_recall"] == 0.0
    assert metrics["end_to_end_recall"] == 0.0
    assert metrics["fn_capture"] == 8
    assert metrics["fn_end_to_end"] == 8
    assert metrics["precision"] is None


def test_deu_and_istanbul_university_listing_pages_are_public_verified():
    sources = {source.key: source for source in list_sources()}
    for key in ("deu_hospital_purchase", "istanbul_university_piyasa"):
        source = sources[key]
        assert source.public_access_status == "verified"
        assert source.adapter_kind == "none"
        assert report_group_for(source) == "public_hospital_sources"


def test_medicana_supplier_registration_lead_remains_target_only():
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    target = targets["medicana"]
    assert target["registry_status"] == "target_only"
    assert target["registry_key"] == ""
    assert target["url_status"] == "supplier_registration_only"
    assert target["candidate_url"] == "https://www.medicana.com.tr/sizi-dinliyoruz/tedarikcimiz-olun"


def test_yuregir_hospital_purchase_listing_is_public_verified_catalog_only():
    source = {item.key: item for item in list_sources()}["yuregir_hospital_purchase"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert report_group_for(source) == "public_hospital_sources"


def test_corum_erololcok_purchase_menu_is_catalog_only():
    source = {item.key: item for item in list_sources()}["corum_erololcok_purchase"]
    assert source.public_access_status == "not_verified"
    assert source.adapter_kind == "none"
    assert report_group_for(source) == "public_hospital_sources"


def test_5ocak_hospital_public_purchase_listing_is_verified_but_adapter_unimplemented():
    source = {item.key: item for item in list_sources()}["adan_5ocak_hospital_purchase"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "public_hospital_sources"

    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    target = targets["adan_5ocak_hospital"]
    assert target["registry_status"] == "source_catalogued"
    assert target["registry_key"] == "adan_5ocak_hospital_purchase"
    assert target["candidate_url"] == source.url


def test_november_30_public_hospital_discovery_sources_are_categorized():
    sources = {source.key: source for source in list_sources()}
    expected = {
        "bozok_hospital_purchase": "verified",
        "bursa_city_hospital_purchase": "not_verified",
        "adanakarsiyaka_hospital_purchase": "verified",
        "cerkezkoy_hospital_purchase": "verified",
        "ulucanlar_eye_hospital_purchase": "not_verified",
        "cukurova_state_hospital_purchase": "verified",
    }
    for key, status in expected.items():
        source = sources[key]
        assert source.public_access_status == status
        assert source.adapter_kind == "none"
        assert report_group_for(source) == "public_hospital_sources"


def test_new_public_hospital_targets_reconcile_to_registry():
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    source_by_key = {source.key: source for source in list_sources()}
    expected = {
        "bozok_hospital": "bozok_hospital_purchase",
        "bursa_city_hospital": "bursa_city_hospital_purchase",
        "adanakarsiyaka": "adanakarsiyaka_hospital_purchase",
        "cerkezkoy": "cerkezkoy_hospital_purchase",
        "ulucanlar_eye": "ulucanlar_eye_hospital_purchase",
        "cukurova_state": "cukurova_state_hospital_purchase",
        "kayseri_city_hospital": "kayseri_city_hospital_purchase",
        "medipol_university": "medipol_university_procurement",
        "akdeniz_university_hospital": "akdeniz_hospital_procurement",
        "sivas_state_hospital": "sivas_state_hospital_purchase",
        "adiyaman_eah": "adiyaman_eah_purchase",
        "selcuk_university_hospital": "selcuk_university_hospital_purchase",
        "dr_ekrem_tok": "dr_ekrem_tok_purchase",
        "yuregir_hospital": "yuregir_hospital_purchase",
        "sincan_eah": "sincan_eah_purchase",
        "ksu_hospital": "ksu_hospital_purchase",
    }
    for target_id, key in expected.items():
        row = targets[target_id]
        source = source_by_key[key]
        assert row["registry_status"] == "source_catalogued"
        assert row["registry_key"] == key
        assert row["candidate_url"] == source.url


def test_kayseri_city_hospital_public_listing_and_ophthalmology_archive_are_verified():
    source = {item.key: item for item in list_sources()}["kayseri_city_hospital_purchase"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "public_hospital_sources"


def test_medipol_and_akdeniz_public_listing_pages_are_verified():
    sources = {source.key: source for source in list_sources()}
    for key in ("medipol_university_procurement", "akdeniz_hospital_procurement"):
        source = sources[key]
        assert source.public_access_status == "verified"
        assert source.adapter_kind == "none"
        assert source.enabled is False



def test_yozgat_bozok_hospital_public_listing_verified_but_adapter_unimplemented():
    source = {item.key: item for item in list_sources()}["bozok_hospital_purchase"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "public_hospital_sources"


def test_ksu_hospital_public_listing_verified_but_adapter_unimplemented():
    source = {item.key: item for item in list_sources()}["ksu_hospital_purchase"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "public_hospital_sources"

def test_full_target_inventory_reconciliation_after_discovery():
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        inventory_rows = list(csv.DictReader(f))
    registry_rows = [{"key": source.key, "url": source.url} for source in list_sources()]
    metrics = target_inventory_metrics(path, registry_rows)
    assert metrics["targets_total"] == len(inventory_rows)
    assert metrics["source_catalogued"] == sum(row["registry_status"] == "source_catalogued" for row in inventory_rows)
    assert metrics["target_only"] == sum(row["registry_status"] == "target_only" for row in inventory_rows)
    assert metrics["missing_registry_reference"] == []
    assert metrics["url_mismatch"] == []


def test_sivas_state_hospital_public_listing_is_verified_but_adapter_unimplemented():
    source = {item.key: item for item in list_sources()}["sivas_state_hospital_purchase"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "public_hospital_sources"


def test_trakya_university_public_listing_is_verified_but_adapter_disabled():
    source = {item.key: item for item in list_sources()}["trakya_university_procurement"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "public_hospital_sources"


def test_adiyaman_eah_public_listing_is_verified_but_adapter_not_implemented():
    source = {item.key: item for item in list_sources()}["adiyaman_eah_purchase"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "public_hospital_sources"

def test_selcuk_university_hospital_index_is_catalog_only_unverified():
    source = {item.key: item for item in list_sources()}["selcuk_university_hospital_purchase"]
    assert source.public_access_status == "not_verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "public_hospital_sources"

def test_seyhan_state_hospital_public_listing_verified_but_adapter_unimplemented():
    source = {item.key: item for item in list_sources()}["seyhan_state_hospital_purchase"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "public_hospital_sources"


def test_ege_university_dsim_purchase_is_catalog_only_unverified():
    source = {item.key: item for item in list_sources()}["ege_university_dsim_purchase"]
    assert source.public_access_status == "not_verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "public_hospital_sources"

def test_dr_ekrem_tok_hospital_public_listing_verified_but_adapter_unimplemented():
    source = {item.key: item for item in list_sources()}["dr_ekrem_tok_purchase"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "public_hospital_sources"


def test_sincan_eah_purchase_listing_is_public_verified_but_adapter_unimplemented():
    source = {item.key: item for item in list_sources()}["sincan_eah_purchase"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "public_hospital_sources"


def test_baskent_university_hospital_purchase_listing_is_catalogued_public_verified():
    source = {item.key: item for item in list_sources()}["baskent_university_procurement"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "foundation_universities"


def test_baskent_target_reconciles_to_source_registry():
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    target = targets["baskent_university_hospital"]
    source = {item.key: item for item in list_sources()}["baskent_university_procurement"]
    assert target["registry_status"] == "source_catalogued"
    assert target["registry_key"] == "baskent_university_procurement"
    assert target["candidate_url"] == source.url



def test_okan_and_yeditepe_hospital_listings_are_public_verified_but_unimplemented():
    sources = {item.key: item for item in list_sources()}
    keys = ("okan_university_hospital_procurement", "yeditepe_university_hospital_procurement")
    for key in keys:
        source = sources[key]
        assert source.public_access_status == "verified"
        assert source.adapter_kind == "none"
        assert source.enabled is False
        assert report_group_for(source) == "foundation_universities"


def test_okan_yeditepe_sources_and_biruni_target_reconcile():
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    sources = {item.key: item for item in list_sources()}
    for target_id, key in (
        ("okan_university_hospital", "okan_university_hospital_procurement"),
        ("yeditepe_university_hospital", "yeditepe_university_hospital_procurement"),
    ):
        target = targets[target_id]
        source = sources[key]
        assert target["registry_status"] == "source_catalogued"
        assert target["registry_key"] == key
        assert target["candidate_url"] == source.url
    biruni = targets["biruni_university_hospital"]
    assert biruni["registry_status"] == "target_only"
    assert biruni["registry_key"] == ""
    assert biruni["url_status"] == "purchase_unit_only"

def test_kizilay_logistics_public_listing_is_verified_and_reconciled():
    source = {item.key: item for item in list_sources()}["kizilay_logistics"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "kizilay"

    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    target = targets["kizilay_logistics"]
    assert target["registry_status"] == "source_catalogued"
    assert target["registry_key"] == "kizilay_logistics"
    assert target["candidate_url"] == source.url


def test_kilis_state_hospital_target_reconciles_to_verified_catalog_source():
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    source = {item.key: item for item in list_sources()}["kilis_state_hospital_purchase"]
    target = targets["kilis_state_hospital"]
    assert target["registry_status"] == "source_catalogued"
    assert target["registry_key"] == source.key
    assert target["candidate_url"] == source.url
    assert target["url_status"] == "public_listing_verified"
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False


def test_mersin_university_hospital_target_reconciles_to_existing_source():
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    source = {item.key: item for item in list_sources()}["mersin_university_hospital_purchase"]
    target = targets["mersin_university_hospital"]
    assert target["registry_status"] == "source_catalogued"
    assert target["registry_key"] == source.key
    assert target["candidate_url"] == source.url
    assert target["url_status"] == "public_listing_verified"
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False


def test_konya_city_hospital_target_is_catalog_only_and_reconciles_to_registry():
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    source = {item.key: item for item in list_sources()}["konya_city_hospital_purchase"]
    target = targets["konya_city_hospital"]
    assert target["registry_status"] == "source_catalogued"
    assert target["registry_key"] == source.key
    assert target["candidate_url"] == source.url
    assert target["url_status"] == "catalog_only"
    assert source.public_access_status == "not_verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False

def test_ankara_bilkent_city_hospital_target_reconciles_to_public_catalog_source():
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    source = {item.key: item for item in list_sources()}["ankara_bilkent_city_hospital_purchase"]
    target = targets["ankara_bilkent_city_hospital"]
    assert target["registry_status"] == "source_catalogued"
    assert target["registry_key"] == source.key
    assert target["candidate_url"] == source.url
    assert target["url_status"] == "public_listing_verified"
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False


def test_ankara_etlik_city_hospital_target_reconciles_to_verified_source():
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    source = {item.key: item for item in list_sources()}["ankara_etlik_city_hospital_purchase"]
    target = targets["ankara_etlik_city_hospital"]
    assert target["registry_status"] == "source_catalogued"
    assert target["registry_key"] == source.key
    assert target["candidate_url"] == source.url
    assert target["url_status"] == "public_listing_verified"
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False



def test_erciyes_inonu_targets_reconcile_with_distinct_source_statuses():
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    sources = {item.key: item for item in list_sources()}
    erciyes = sources["erciyes_hospital_dsim_purchase"]
    erciyes_target = targets["erciyes_hospital"]
    assert erciyes_target["registry_key"] == erciyes.key
    assert erciyes_target["candidate_url"] == erciyes.url
    assert erciyes_target["url_status"] == "public_listing_verified"
    assert erciyes.public_access_status == "verified"
    assert erciyes.adapter_kind == "none" and erciyes.enabled is False
    inonu = sources["inonu_hospital_purchase"]
    inonu_target = targets["inonu_university_hospital"]
    assert inonu_target["registry_key"] == inonu.key
    assert inonu_target["candidate_url"] == inonu.url
    assert inonu_target["url_status"] == "official_index_search_only"
    assert inonu.public_access_status == "not_verified"
    assert inonu.adapter_kind == "none" and inonu.enabled is False



def test_toros_state_hospital_purchase_listing_is_public_verified_catalog_only():
    sources = {item.key: item for item in list_sources()}
    source = sources["toros_state_hospital_purchase"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "public_hospital_sources"

    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    target = targets["toros_state_hospital"]
    assert target["registry_status"] == "source_catalogued"
    assert target["registry_key"] == source.key
    assert target["candidate_url"] == source.url
    assert target["url_status"] == "public_listing_verified"


def test_sivas_numune_hospital_purchase_listing_is_public_verified_catalog_only():
    sources = {item.key: item for item in list_sources()}
    source = sources["sivas_numune_hospital_purchase"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert report_group_for(source) == "public_hospital_sources"

    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    target = targets["sivas_numune_hospital"]
    assert target["registry_status"] == "source_catalogued"
    assert target["registry_key"] == source.key
    assert target["candidate_url"] == source.url
    assert target["url_status"] == "public_listing_verified"

def test_december_1_catalog_only_candidates_are_disabled_and_reconciled():
    expected = {
        "yenimahalle_eah_purchase": ("yenimahalleeah.saglik.gov.tr/TR-395872/satin-alma.html", "yenimahalle_eah"),
        "erzin_state_hospital_purchase": ("erzindh.saglik.gov.tr/TR-608304/dogrudan-temin.html", "erzin_state_hospital"),
        "cankiri_state_hospital_purchase": ("cankiridh.saglik.gov.tr/TR-437637/dogrudan-temin-22-f.html", "cankiri_state_hospital"),
    }
    sources = {source.key: source for source in list_sources()}
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    for key, (url_suffix, target_id) in expected.items():
        source = sources[key]
        assert source.public_access_status == "not_verified"
        assert source.adapter_kind == "none"
        assert source.enabled is False
        assert url_suffix in source.url
        assert report_group_for(source) == "public_hospital_sources"
        row = targets[target_id]
        assert row["registry_status"] == "source_catalogued"
        assert row["registry_key"] == key
        assert row["url_status"] == "catalog_only"
        assert row["candidate_url"] == source.url

def test_december_1_ufuk_amasya_konya_numune_sources_reconcile():
    expected = {
        "ufuk_university_purchase": ("https://www.ufuk.edu.tr/home/duyurular/satin-alma-ve-ihale-mudurlugu-duyurulari", "ufuk_university", "verified", "foundation_universities"),
        "amasya_university_purchase": ("https://imidb.amasya.edu.tr/", "amasya_university", "verified", "public_hospital_sources"),
        "konya_numune_hospital_purchase": ("https://konyanumumedh.saglik.gov.tr/TR-1516824/dogrudan-temin-ilanlari.html", "konya_numune_hospital", "not_verified", "public_hospital_sources"),
    }
    sources = {source.key: source for source in list_sources()}
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    for key, (url, target_id, status, report_group) in expected.items():
        source = sources[key]
        assert source.public_access_status == status
        assert source.adapter_kind == "none"
        assert source.enabled is False
        assert source.url == url
        assert report_group_for(source) == report_group
        row = targets[target_id]
        assert row["registry_status"] == "source_catalogued"
        assert row["registry_key"] == key
        assert row["candidate_url"] == source.url
        assert row["url_status"] == ("public_listing_verified" if status == "verified" else "catalog_only")


def test_december_1_cinar_sarkoy_balikesir_and_burhaniye_sources_reconcile():
    expected = {
        "cinar_state_hospital_purchase": ("https://cinardh.saglik.gov.tr/TR-1274644/dogrudan-temin-alimlar.html", "cinar_state_hospital", "verified", "public_listing_verified"),
        "sarkoy_state_hospital_purchase": ("https://sarkoydh.saglik.gov.tr/TR-1632753/dogrudan-temin.html", "sarkoy_state_hospital", "not_verified", "catalog_only"),
        "balikesir_ism_direct_purchase": ("https://balikesirism.saglik.gov.tr/TR-109482/dogrudan-temin.html", "balikesir_ism", "not_verified", "catalog_only"),
        "balikesir_university_hospital_purchase": ("https://hbys1.balikesir.edu.tr/MiaMedPortal/", "balikesir_university_hospital", "not_verified", "catalog_only"),
    }
    sources = {source.key: source for source in list_sources()}
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    for key, (url, target_id, status, url_status) in expected.items():
        source = sources[key]
        assert source.url == url
        assert source.public_access_status == status
        assert source.adapter_kind == "none"
        assert source.enabled is False
        row = targets[target_id]
        assert row["registry_status"] == "source_catalogued"
        assert row["registry_key"] == key
        assert row["candidate_url"] == url
        assert row["url_status"] == url_status

    cinar = sources["cinar_state_hospital_purchase"]
    assert report_group_for(cinar) == "public_hospital_sources"
    assert report_group_for(sources["sarkoy_state_hospital_purchase"]) == "public_hospital_sources"
    burhaniye_source = sources["burhaniye_state_hospital_open_tenders"]
    assert burhaniye_source.url == "https://burhaniyedh.saglik.gov.tr/TR-1292487/acik-ihaleler.html"
    assert burhaniye_source.public_access_status == "verified"
    assert burhaniye_source.adapter_kind == "none"
    assert burhaniye_source.enabled is False
    burhaniye = targets["burhaniye_state_hospital"]
    assert burhaniye["registry_status"] == "source_catalogued"
    assert burhaniye["registry_key"] == "burhaniye_state_hospital_open_tenders"
    assert burhaniye["candidate_url"] == burhaniye_source.url
    assert burhaniye["url_status"] == "public_listing_verified"



def test_firat_hospital_purchase_catalog_only_reconciles():
    source = {s.key: s for s in list_sources()}["firat_hospital_purchase"]
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    row = targets["firat_university_hospital"]
    assert source.url == "https://donersermy.firat.edu.tr/satinalma.aspx"
    assert source.public_access_status == "not_verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert row["registry_status"] == "source_catalogued"
    assert row["registry_key"] == "firat_hospital_purchase"
    assert row["candidate_url"] == source.url
    assert row["url_status"] == "catalog_only"


def test_afsu_hospital_purchase_is_reconciled():
    source = {s.key: s for s in list_sources()}["afsu_hospital_purchase"]
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    row = targets["afsu_hospital"]
    assert source.public_access_status == "verified"
    assert report_group_for(source) == "public_hospital_sources"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert row["registry_status"] == "source_catalogued"
    assert row["registry_key"] == "afsu_hospital_purchase"
    assert row["url_status"] == "public_listing_verified"

def test_comu_hospital_purchase_reconciles_catalog_only():
    source = {s.key: s for s in list_sources()}["comu_hospital_purchase"]
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    row = targets["comu_hospital"]
    assert source.url == "https://onlinehastane.comu.edu.tr/HbysWeb/ESatinAlma/Ihaleler.aspx"
    assert source.public_access_status == "not_verified"
    assert report_group_for(source) == "public_hospital_sources"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert row["registry_status"] == "source_catalogued"
    assert row["registry_key"] == "comu_hospital_purchase"
    assert row["candidate_url"] == source.url
    assert row["url_status"] == "catalog_only"

def test_dr_ersin_arslan_eah_purchase_reconciles_public_verified_without_adapter():
    source = {s.key: s for s in list_sources()}["dr_ersin_arslan_eah_purchase"]
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    row = targets["dr_ersin_arslan_eah"]
    assert source.url == "https://drersinarslaneah.saglik.gov.tr/TR-632421/satin-alma.html"
    assert source.public_access_status == "verified"
    assert report_group_for(source) == "public_hospital_sources"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert row["registry_status"] == "source_catalogued"
    assert row["registry_key"] == "dr_ersin_arslan_eah_purchase"
    assert row["url_status"] == "public_listing_verified"

def test_adana_city_hospital_is_catalog_only_pending_direct_access():
    source = {s.key: s for s in list_sources()}["adana_city_hospital_purchase"]
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    row = targets["adana_city_hospital"]
    assert source.url == "https://adanasehir.saglik.gov.tr/TR%2C46187/satinalma.html"
    assert source.public_access_status == "not_verified"
    assert report_group_for(source) == "public_hospital_sources"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert row["registry_status"] == "source_catalogued"
    assert row["registry_key"] == "adana_city_hospital_purchase"
    assert row["url_status"] == "catalog_only"


def test_bozok_hospital_purchase_reconciles_public_verified_without_adapter():
    source = {s.key: s for s in list_sources()}["bozok_hospital_purchase"]
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    row = targets["bozok_hospital"]
    assert source.url == "https://hastane.bozok.edu.tr/"
    assert source.public_access_status == "verified"
    assert report_group_for(source) == "public_hospital_sources"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert row["registry_status"] == "source_catalogued"
    assert row["registry_key"] == "bozok_hospital_purchase"
    assert row["url_status"] == "public_listing_verified"


def test_gazi_hospital_target_reconciled_public_listing_without_adapter():
    source = {s.key: s for s in list_sources()}["gazi_hospital_purchase"]
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    row = targets["gazi_hospital"]
    assert source.url == "https://ihale.gazi.edu.tr/Public/Index"
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert row["registry_status"] == "source_catalogued"
    assert row["registry_key"] == "gazi_hospital_purchase"
    assert row["url_status"] == "public_listing_verified"


def test_akdeniz_hospital_target_reconciled_public_listing_without_adapter():
    source = {s.key: s for s in list_sources()}["akdeniz_hospital_procurement"]
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    row = targets["akdeniz_university_hospital"]
    assert source.url == "https://hastanelab.akdeniz.edu.tr/HbysWeb/ESatinalma/Ihaleler.aspx"
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert row["registry_status"] == "source_catalogued"
    assert row["registry_key"] == "akdeniz_hospital_procurement"
    assert row["url_status"] == "public_listing_verified"


def test_medipol_hospital_target_reconciled_public_listing_without_adapter():
    source = {s.key: s for s in list_sources()}["medipol_university_procurement"]
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    row = targets["medipol_university"]
    assert source.url == "https://www.medipol.edu.tr/universite/ihaleler"
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert row["registry_status"] == "source_catalogued"
    assert row["registry_key"] == "medipol_university_procurement"
    assert row["url_status"] == "public_listing_verified"


def test_cukurova_state_hospital_2026_feed_remains_disabled_and_unverified():
    source = {s.key: s for s in list_sources()}["cukurova_state_hospital_purchase_2026"]
    assert source.public_access_status == "not_verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False


def test_batman_iluh_target_reconciles_to_verified_catalog_only_source():
    source = {s.key: s for s in list_sources()}["batman_iluh_dh_purchase"]
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    row = targets["batman_iluh_dh"]
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert row["registry_status"] == "source_catalogued"
    assert row["registry_key"] == "batman_iluh_dh_purchase"
    assert row["url_status"] == "public_listing_verified"

def test_izmir_ism_direct_purchase_is_verified_catalog_only_and_reconciled():
    source = {s.key: s for s in list_sources()}["izmir_ism_direct_purchase"]
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    row = targets["izmir_ism"]
    assert source.url == "https://www.ism.gov.tr/Y_DogrudanTeminYayin.aspx"
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
    assert row["target_type"] == "public_health_department"
    assert row["registry_status"] == "source_catalogued"
    assert row["registry_key"] == source.key
    assert row["candidate_url"] == source.url
    assert row["url_status"] == "public_listing_verified"


def test_fethiye_remains_target_only_while_kapakli_is_catalogued_separately():
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}
    fethiye = targets["fethiye_state_hospital"]
    assert fethiye["registry_status"] == "target_only"
    assert fethiye["registry_key"] == ""
    assert fethiye["url_status"] == "purchase_unit_only"
    kapakli = targets["cosb_kapakli_state_hospital"]
    assert kapakli["registry_status"] == "source_catalogued"
    assert kapakli["registry_key"] == "kapakli_state_hospital_purchase"
    assert kapakli["url_status"] == "catalog_only"


def test_gazi_ihsis_is_secondary_portal_without_duplicate_target_row():
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    gazi_rows = [row for row in rows if row["target_id"] == "gazi_hospital"]
    assert len(gazi_rows) == 1
    assert gazi_rows[0]["registry_key"] == "gazi_hospital_purchase"
    assert "gazi_ihsis_procurement" in gazi_rows[0]["notes"]


def test_december_2_tekirdag_and_beykent_sources_are_catalogued_without_adapters():
    from app.collector.source_catalog import SOURCES as SOURCE_CATALOG

    sources = {source.key: source for source in list_sources()}
    catalog = {source.key: source for source in SOURCE_CATALOG}

    tekirdag = sources["tekirdag_municipal_purchase"]
    assert tekirdag.url == "https://www.tekirdag.bel.tr/ihale_ve_duyurular"
    assert tekirdag.public_access_status == "verified"
    assert tekirdag.adapter_kind == "none"
    assert tekirdag.enabled is False
    assert report_group_for(tekirdag) == "municipalities"

    beykent = sources["beykent_university_hospital_procurement"]
    assert beykent.url == "https://www.beykent.edu.tr/ihaleler"
    assert beykent.public_access_status == "not_verified"
    assert beykent.adapter_kind == "none"
    assert beykent.enabled is False
    assert report_group_for(beykent) == "foundation_universities"

    assert tekirdag.key in catalog and beykent.key in catalog

    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = {row["target_id"]: row for row in csv.DictReader(f)}

    tekirdag_target = targets["bb_tekirdag"]
    assert tekirdag_target["registry_status"] == "source_catalogued"
    assert tekirdag_target["registry_key"] == tekirdag.key
    assert tekirdag_target["candidate_url"] == tekirdag.url
    assert tekirdag_target["url_status"] == "public_listing_verified"

    beykent_target = targets["beykent_university_hospital"]
    assert beykent_target["registry_status"] == "source_catalogued"
    assert beykent_target["registry_key"] == beykent.key
    assert beykent_target["candidate_url"] == beykent.url
    assert beykent_target["url_status"] == "catalog_only"

    metrics = target_inventory_metrics(path, [{"key": s.key, "url": s.url} for s in list_sources()])
    assert metrics["missing_registry_reference"] == []
    assert metrics["url_mismatch"] == []
