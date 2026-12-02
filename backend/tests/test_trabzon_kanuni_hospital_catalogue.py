import csv
from pathlib import Path

from app.collector.registry import list_sources
from app.collector.source_catalog import AGGREGATORS, SOURCES


def test_trabzon_kanuni_procurement_listing_is_public_verified_and_catalog_only():
    key = "trabzon_kanuni_hospital_purchase"
    url = "https://trabzonkanunieah.saglik.gov.tr/TR-869403/satinalma-ilanlari.html"

    registry_matches = [source for source in list_sources() if source.key == key]
    catalogue_matches = [source for source in SOURCES if source.key == key]
    aggregator_matches = [source for source in AGGREGATORS if source.key == key]

    assert len(registry_matches) == 1
    assert len(catalogue_matches) == 1
    assert aggregator_matches == []
    assert sum(source.url == url for source in list_sources()) == 1
    assert sum(source.url == url for source in SOURCES) == 1

    registry = registry_matches[0]
    catalogue = catalogue_matches[0]
    assert registry.url == url
    assert registry.official is True
    assert registry.enabled is False
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert catalogue.url == url
    assert catalogue.official is True

    inventory_path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with inventory_path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    targets = [row for row in rows if row["target_id"] == "trabzon_kanuni_eah"]
    assert len(targets) == 1
    assert targets[0]["registry_status"] == "source_catalogued"
    assert targets[0]["registry_key"] == key
    assert targets[0]["candidate_url"] == url
    assert targets[0]["url_status"] == "public_listing_verified"
