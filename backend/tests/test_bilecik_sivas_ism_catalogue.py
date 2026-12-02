from csv import DictReader
from pathlib import Path

from app.collector.registry import list_sources
from app.collector.source_catalog import SOURCES


def _inventory_rows():
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(DictReader(handle))


def test_bilecik_and_sivas_ism_official_listings_are_catalogued_disabled_and_adapter_free():
    expected = {
        "bilecik_eah_direct_purchase": (
            "https://bilecikeah.saglik.gov.tr/TR,95568/dogrudan-temin.html",
            "public_hospital",
        ),
        "sivas_ism_direct_purchase": (
            "https://sivasism.saglik.gov.tr/TR-1902/dogrudan-temin.html",
            "agency",
        ),
    }
    registry = {source.key: source for source in list_sources()}
    catalogue = {source.key: source for source in SOURCES}

    for key, (url, group) in expected.items():
        assert key in registry
        assert key in catalogue
        assert registry[key].official is True
        assert registry[key].enabled is False
        assert registry[key].public_access_status == "verified"
        assert registry[key].adapter_kind == "none"
        assert registry[key].url == url
        assert catalogue[key].official is True
        assert catalogue[key].url == url
        assert catalogue[key].group == group

    rows = {row["target_id"]: row for row in _inventory_rows()}
    expected_targets = {
        "bilecik_eah": ("bilecik_eah_direct_purchase", "public_listing_verified"),
        "sivas_ism": ("sivas_ism_direct_purchase", "public_listing_verified"),
    }
    for target_id, (registry_key, url_status) in expected_targets.items():
        assert target_id in rows
        assert rows[target_id]["registry_status"] == "source_catalogued"
        assert rows[target_id]["registry_key"] == registry_key
        assert rows[target_id]["url_status"] == url_status


def test_etimesgut_is_target_only_until_a_current_public_listing_is_verified():
    target_id = "etimesgut_sehit_sait_erturk_dh"
    registry_key = "etimesgut_sehit_sait_erturk_purchase"
    registry = {source.key for source in list_sources()}
    catalogue = {source.key for source in SOURCES}
    rows = [row for row in _inventory_rows() if row["target_id"] == target_id]

    assert registry_key not in registry
    assert registry_key not in catalogue
    assert len(rows) == 1
    assert rows[0]["registry_status"] == "target_only"
    assert rows[0]["registry_key"] == ""
    assert rows[0]["url_status"] == "purchase_unit_only"
