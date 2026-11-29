from app.collector.source_coverage import audit, runtime_keys

def test_runtime_allowlist_keys_are_registered():
    rows, missing = audit()
    assert missing == []
    assert set(runtime_keys()) <= {row["key"] for row in rows}

def test_audit_distinguishes_runtime_configured_from_catalog_only():
    rows, missing = audit()
    assert missing == []
    active = {row["key"] for row in rows if row["status"] == "runtime-configured"}
    catalog = {row["key"] for row in rows if row["status"] == "catalog-only"}
    assert active == set(runtime_keys())
    assert active.isdisjoint(catalog)
    assert active and catalog

def test_audit_never_claims_scan_success():
    rows, missing = audit()
    assert missing == []
    assert all(row["status"] in {"runtime-configured", "catalog-only"} for row in rows)
