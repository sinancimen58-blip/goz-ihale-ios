from app.collector import source_coverage
from app.collector.source_coverage import audit, runtime_keys

BASELINE = "khgm_central_notices,dmo,pau_hospital_purchase,kizilay,bezmialem_ihale,yeniyuzyil_eihale"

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


def test_audit_reports_adapter_config_and_latest_local_scan(monkeypatch, tmp_path):
    import sqlite3
    db_path = tmp_path / "scan_runs.db"
    with sqlite3.connect(db_path) as db:
        db.execute("CREATE TABLE scan_runs (id INTEGER PRIMARY KEY, source_key TEXT, status TEXT, finished_at TEXT)")
        db.execute("INSERT INTO scan_runs (source_key,status,finished_at) VALUES ('dmo','success','2026-11-29 05:00:00')")
        db.execute("INSERT INTO scan_runs (source_key,status,finished_at) VALUES ('dmo','error','2026-11-29 05:05:00')")
        db.execute("INSERT INTO scan_runs (source_key,status,finished_at) VALUES ('pau_hospital_purchase','success','2026-11-29 05:01:00')")
    monkeypatch.setenv("GOZ_IHALE_ENABLED_SOURCE_KEYS", "dmo,pau_hospital_purchase")
    monkeypatch.setenv("GOZ_IHALE_HTML_SOURCE_KEYS", "dmo,pau_hospital_purchase")
    monkeypatch.setenv("GOZ_IHALE_SCAN_DB", str(db_path))
    rows, missing = audit()
    assert missing == []
    by_key = {row["key"]: row for row in rows}
    assert by_key["dmo"]["adapter_configured"] is True
    assert by_key["dmo"]["scan_status"] == "error"
    assert by_key["dmo"]["latest_scan_at"] == "2026-11-29 05:05:00"
    assert by_key["pau_hospital_purchase"]["scan_status"] == "success"
    assert by_key["ekap"]["scan_status"] == "not_recorded"

def test_public_access_is_separate_from_adapter_and_scan(monkeypatch, tmp_path):
    monkeypatch.setenv("GOZ_IHALE_ENABLED_SOURCE_KEYS", BASELINE)
    monkeypatch.setenv("GOZ_IHALE_HTML_SOURCE_KEYS", BASELINE)
    monkeypatch.setenv("GOZ_IHALE_SCAN_DB", str(tmp_path / "missing_scan_ledger.db"))
    rows, missing = audit()
    assert missing == []
    by_key = {row["key"]: row for row in rows}
    kizilay = by_key["kizilay"]
    assert kizilay["public_access_status"] == "verified"
    assert kizilay["adapter_implemented"] is True
    assert kizilay["adapter_kind"] == "official_html"
    assert kizilay["adapter_configured"] is True
    assert kizilay["scan_status"] == "not_recorded"
    dmo = by_key["dmo"]
    assert dmo["public_access_status"] == "verified"
    assert dmo["adapter_implemented"] is True
    assert dmo["adapter_kind"] == "official_html"
    assert dmo["adapter_configured"] is True
