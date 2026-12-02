from app.collector.registry import SOURCES, list_sources, get_source

def test_registry_has_broad_source_coverage():
    keys = {source.key for source in SOURCES}
    assert {"ekap", "kik", "dmo", "khgm_central", "khgm_central_notices", "khgm_supply", "deu_hospital_purchase", "pau_hospital_purchase", "ushas", "kizilay", "kizilay_logistics", "tika", "presidency_support", "tdt", "turksoy", "turkpa", "turkic_academy", "turkic_fund", "ilan", "resmigazete", "ted", "undp", "worldbank", "ebrd", "ihaletara", "ihale365", "bezmialem_ihale", "sivas_cumhuriyet_bap_purchase", "hacettepe_hospital_purchase", "cukurova_university_procurement", "kayseri_city_hospital_purchase", "medipol_university_procurement", "akdeniz_hospital_procurement", "baskent_university_procurement", "okan_university_hospital_procurement", "yeditepe_university_hospital_procurement", "ksu_hospital_purchase", "ktu_purchase_system", "kilis_state_hospital_purchase", "konya_city_hospital_purchase", "ankara_bilkent_city_hospital_purchase", "ankara_etlik_city_hospital_purchase", "erciyes_hospital_dsim_purchase", "inonu_hospital_purchase", "toros_state_hospital_purchase"} <= keys

def test_sources_are_disabled_by_default():
    assert all(source.enabled is False for source in SOURCES)

def test_aggregators_are_not_official_sources():
    assert get_source("ihaletara").official is False
    assert get_source("ihale365").official is False

def test_kizilay_has_reviewed_public_html_adapter():
    source = get_source("kizilay")
    assert source is not None
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "official_html"
    assert source.enabled is False

def test_group_filter():
    assert all(source.source_group == "international" for source in list_sources("international"))

def test_researched_sources_are_disabled_and_statuses_are_distinct():
    by_key = {source.key: source for source in SOURCES}
    assert all(by_key[key].enabled is False for key in ("bezmialem_ihale", "yeniyuzyil_eihale", "sivas_cumhuriyet_bap_purchase", "hacettepe_hospital_purchase", "cukurova_university_procurement"))
    assert by_key["bezmialem_ihale"].public_access_status == "verified"
    assert by_key["bezmialem_ihale"].adapter_kind == "official_html"
    assert by_key["yeniyuzyil_eihale"].public_access_status == "verified"
    assert by_key["yeniyuzyil_eihale"].adapter_kind == "official_html"
    assert by_key["sivas_cumhuriyet_bap_purchase"].public_access_status == "verified"
    assert by_key["sivas_cumhuriyet_bap_purchase"].adapter_kind == "official_html"
    assert by_key["hacettepe_hospital_purchase"].public_access_status == "verified"
    assert by_key["hacettepe_hospital_purchase"].adapter_kind == "none"
    assert by_key["cukurova_university_procurement"].public_access_status == "not_verified"
    assert by_key["sivas_numune_hospital_purchase"].public_access_status == "verified"
    assert by_key["sivas_numune_hospital_purchase"].adapter_kind == "none"
    assert by_key["sivas_numune_hospital_purchase"].enabled is False


def test_ktu_purchase_listing_is_public_verified_but_disabled():
    source = get_source("ktu_purchase_system")
    assert source is not None
    assert source.url == "https://online.ktu.edu.tr/ilanListesi.aspx"
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False


def test_kilis_state_hospital_purchase_is_public_verified_but_disabled():
    source = get_source("kilis_state_hospital_purchase")
    assert source is not None
    assert source.url == "https://kilisism.saglik.gov.tr/TR-39787/dogrudan-temin.html"
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False


def test_batman_iluh_purchase_listing_is_public_verified_but_disabled():
    source = get_source("batman_iluh_dh_purchase")
    assert source is not None
    assert source.source_group == "public_hospital"
    assert source.url == "https://batmaniluhdh.saglik.gov.tr/TR-8412/dogrudan-temin.html"
    assert source.public_access_status == "verified"
    assert source.adapter_kind == "none"
    assert source.enabled is False
