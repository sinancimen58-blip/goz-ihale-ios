import csv
from pathlib import Path

from app.collector.registry import list_sources
from app.collector.source_catalog import SOURCES
from app.collector.source_coverage import report_group_for


def test_antalya_ism_tender_portal_is_public_verified_and_catalog_only():
    key = "antalya_ism_tender_portal"
    url = "https://antalyasm.gov.tr/ihale-portali"

    registry_matches = [source for source in list_sources() if source.key == key]
    catalog_matches = [source for source in SOURCES if source.key == key]

    assert len(registry_matches) == 1
    assert len(catalog_matches) == 1
    registry = registry_matches[0]
    catalog = catalog_matches[0]

    assert registry.url == url
    assert registry.official is True
    assert registry.public_access_status == "verified"
    assert registry.enabled is False
    assert registry.adapter_kind == "none"
    assert report_group_for(registry) == "other_agencies"
    assert catalog.url == url
    assert catalog.official is True

    # Distinct from the existing Alanya hospital iframe and Antalya municipality target.
    all_sources = {source.key: source for source in list_sources()}
    assert all_sources["alanya_hospital_procurement"].url != url

    inventory_path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with inventory_path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    targets = [row for row in rows if row["target_id"] == "ism_antalya"]
    assert len(targets) == 1
    assert targets[0]["registry_status"] == "source_catalogued"
    assert targets[0]["registry_key"] == key
    assert targets[0]["candidate_url"] == url
    assert targets[0]["url_status"] == "public_listing_verified"
