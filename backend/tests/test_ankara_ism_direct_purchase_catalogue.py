import csv
from pathlib import Path

from app.collector.registry import list_sources
from app.collector.source_catalog import AGGREGATORS, SOURCES
from app.collector.source_coverage import report_group_for


def test_ankara_ism_direct_purchase_is_public_verified_and_catalog_only():
    key = "ankara_ism_direct_purchase"
    url = "https://ankaraism.saglik.gov.tr/TR,185202/dogrudan-temin.html"

    registry_matches = [source for source in list_sources() if source.key == key]
    catalog_matches = [source for source in SOURCES if source.key == key]
    aggregator_matches = [source for source in AGGREGATORS if source.key == key]

    assert len(registry_matches) == 1
    assert len(catalog_matches) == 1
    assert aggregator_matches == []

    registry = registry_matches[0]
    catalog = catalog_matches[0]

    assert registry.url == url
    assert registry.official is True
    assert registry.enabled is False
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert report_group_for(registry) == "other_agencies"
    assert catalog.url == url
    assert catalog.official is True
    assert catalog.group == "agency"

    inventory_path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with inventory_path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    targets = [row for row in rows if row["target_id"] == "ism_ankara"]
    assert len(targets) == 1
    assert targets[0]["registry_status"] == "source_catalogued"
    assert targets[0]["registry_key"] == key
    assert targets[0]["candidate_url"] == url
    assert targets[0]["url_status"] == "public_listing_verified"
    assert "Gölbaşı İSM" in targets[0]["notes"]
    assert "oftalmoskop" in targets[0]["notes"]
