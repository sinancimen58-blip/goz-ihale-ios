from csv import DictReader
from pathlib import Path

from app.collector.registry import list_sources
from app.collector.source_catalog import SOURCES


def _inventory_rows():
    path = Path(__file__).resolve().parents[1] / "data" / "procurement_target_inventory.csv"
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(DictReader(handle))


def test_beun_hospital_official_esatinalma_portal_is_catalogued_but_unverified():
    key = "beun_hospital_purchase"
    url = "https://hastaneweb.beun.edu.tr/HbysWeb/ESatinAlma/Ihaleler.aspx"
    registry = {source.key: source for source in list_sources()}
    catalogue = {source.key: source for source in SOURCES}

    assert key in registry
    assert key in catalogue
    assert registry[key].official is True
    assert registry[key].enabled is False
    assert registry[key].public_access_status == "not_verified"
    assert registry[key].adapter_kind == "none"
    assert registry[key].url == url
    assert catalogue[key].official is True
    assert catalogue[key].url == url
    assert catalogue[key].group == "university_hospital"

    rows = {row["target_id"]: row for row in _inventory_rows()}
    assert "beun_hospital" in rows
    assert rows["beun_hospital"]["registry_status"] == "source_catalogued"
    assert rows["beun_hospital"]["registry_key"] == key
    assert rows["beun_hospital"]["url_status"] == "not_verified"
