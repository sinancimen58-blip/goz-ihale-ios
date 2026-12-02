from csv import DictReader
from pathlib import Path

from app.collector.registry import list_sources
from app.collector.source_catalog import SOURCES


def test_selahaddin_eyyubi_official_notice_listing_is_catalogued_without_adapter():
    key = "selahaddin_eyyubi_hospital_purchase"
    source_matches = [item for item in SOURCES if item.key == key]
    registry_matches = [item for item in list_sources() if item.key == key]

    assert len(source_matches) == 1
    assert len(registry_matches) == 1
    source = source_matches[0]
    registry = registry_matches[0]
    expected_url = "https://diyarbakirdh.saglik.gov.tr/TR-115763/ihale-duyurulari.html"

    assert source.official is True
    assert source.url == expected_url
    assert registry.url == expected_url
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False

    inventory_path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with inventory_path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(DictReader(handle))

    target_rows = [row for row in rows if row["target_id"] == "selahaddin_eyyubi_dh"]
    assert len(target_rows) == 1
    assert target_rows[0]["registry_status"] == "source_catalogued"
    assert target_rows[0]["registry_key"] == key
    assert target_rows[0]["url_status"] == "public_listing_verified"
