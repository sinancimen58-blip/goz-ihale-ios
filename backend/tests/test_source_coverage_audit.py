from app.collector import source_coverage
from app.collector.source_coverage import audit, runtime_keys

BASELINE = "khgm_central_notices,dmo,pau_hospital_purchase"

def test_runtime_keys_prefer_environment(monkeypatch):
    monkeypatch.setenv("GOZ_IHALE_ENABLED_SOURCE_KEYS", "dmo,ekap")
    assert runtime_keys() == ("dmo", "ekap")

def test_runtime_keys_read_backend_env_file_when_process_env_missing(monkeypatch, tmp_path):
    env_file = tmp_path / ".env"
    env_file.write_text("GOZ_IHALE_ENABLED_SOURCE_KEYS='ekap, dmo'\n", encoding="utf-8")
    monkeypatch.delenv("GOZ_IHALE_ENABLED_SOURCE_KEYS", raising=False)
    monkeypatch.setattr(source_coverage, "ENV_FILE", env_file)
    assert runtime_keys() == ("ekap", "dmo")

def test_runtime_keys_fall_back_to_setup_defaults(monkeypatch, tmp_path):
    monkeypatch.delenv("GOZ_IHALE_ENABLED_SOURCE_KEYS", raising=False)
    monkeypatch.setattr(source_coverage, "ENV_FILE", tmp_path / "missing.env")
    assert runtime_keys() == tuple(x.strip() for x in BASELINE.split(","))

def test_runtime_allowlist_keys_are_registered(monkeypatch):
    monkeypatch.setenv("GOZ_IHALE_ENABLED_SOURCE_KEYS", BASELINE)
    rows, missing = audit()
    assert missing == []
    assert set(runtime_keys()) <= {row["key"] for row in rows}

def test_audit_distinguishes_runtime_configured_from_catalog_only(monkeypatch):
    monkeypatch.setenv("GOZ_IHALE_ENABLED_SOURCE_KEYS", BASELINE)
    rows, missing = audit()
    assert missing == []
    active = {row["key"] for row in rows if row["status"] == "runtime-configured"}
    catalog = {row["key"] for row in rows if row["status"] == "catalog-only"}
    assert active == set(runtime_keys())
    assert active.isdisjoint(catalog)
    assert active and catalog

def test_audit_never_claims_scan_success(monkeypatch):
    monkeypatch.setenv("GOZ_IHALE_ENABLED_SOURCE_KEYS", BASELINE)
    rows, missing = audit()
    assert missing == []
    assert all(row["status"] in {"runtime-configured", "catalog-only"} for row in rows)
