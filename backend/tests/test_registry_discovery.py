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
