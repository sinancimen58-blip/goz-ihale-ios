from app.collector.source_catalog import SOURCES, AGGREGATORS

def test_discovery_catalog_includes_requested_agencies_and_kizilay():
    by_key = {source.key: source for source in SOURCES}
    assert {"ushas", "kizilay", "tika", "presidency_support"} <= by_key.keys()
    assert all(by_key[key].official for key in ("ushas", "kizilay", "tika", "presidency_support"))
    assert by_key["kizilay"].url == "https://www.kizilay.org.tr/IhaleIlanlari"

def test_discovery_aggregators_are_non_official():
    assert all(source.official is False for source in AGGREGATORS)
