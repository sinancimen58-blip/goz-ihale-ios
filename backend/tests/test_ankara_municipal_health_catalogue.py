from csv import DictReader
from pathlib import Path

from app.collector.registry import list_sources
from app.collector.source_catalog import SOURCES


def test_ankara_municipal_health_listing_is_catalogued_without_adapter():
    key = "ankara_municipal_health"
    url = "https://www.ankara.bel.tr/teskilat-semasi/saglik-isleri-dairesi-baskanligi-91"

    source = {item.key: item for item in SOURCES}[key]
    registry = {item.key: item for item in list_sources()}[key]

    assert source.official is True
    assert source.url == registry.url == url
    assert registry.public_access_status == "verified"
    assert registry.adapter_kind == "none"
    assert registry.enabled is False

    inventory_path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with inventory_path.open(encoding="utf-8", newline="") as handle:
        rows = list(DictReader(handle))

    matches = [row for row in rows if row["target_id"] == "bb_ankara"]
    assert len(matches) == 1
    assert matches[0]["registry_status"] == "source_catalogued"
    assert matches[0]["registry_key"] == key
    assert matches[0]["url_status"] == "public_listing_verified"
