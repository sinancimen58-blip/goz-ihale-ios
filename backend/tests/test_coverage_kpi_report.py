import csv
from pathlib import Path
from scripts.coverage_kpi_report import benchmark_metrics, dedup_metrics, source_metrics, target_inventory_metrics

def test_source_metrics_group_counts():
    rows=[
        {"public_access_status":"verified","adapter_implemented":True,"adapter_configured":True,"scan_status":"success","status":"runtime-configured","group":"national"},
        {"public_access_status":"not_verified","adapter_implemented":False,"adapter_configured":False,"scan_status":"not_recorded","status":"catalog-only","group":"university"},
    ]
    out=source_metrics(rows)
    assert out["discovered"]==2
    assert out["public_verified"]==1
    assert out["latest_scan_success"]==1
    assert out["by_group"]["national"]["adapter_configured"]==1

def test_benchmark_recall_and_precision(tmp_path):
    p=tmp_path/"benchmark.csv"
    p.write_text("reference_id,source_key,manual_relevant,detected,system_relevant\n"
                 "a,dmo,true,true,true\n"
                 "b,dmo,true,false,false\n"
                 "c,dmo,false,true,true\n"
                 "d,dmo,false,true,false\n",encoding="utf-8")
    m=benchmark_metrics(p)
    assert m["reviewed_records"]==4
    assert m["capture_recall"]==50.0
    assert m["end_to_end_recall"]==50.0
    assert m["precision"]==50.0
    assert m["fn_capture"]==1
    assert m["fp"]==1

def test_empty_benchmark_reports_unmeasured(tmp_path):
    p=tmp_path/"benchmark.csv"
    p.write_text("reference_id,source_key,manual_relevant,detected,system_relevant,reviewed_at,notes\n",encoding="utf-8")
    assert benchmark_metrics(p)["end_to_end_recall"] is None

def test_dedup_metrics_counts_cross_source_observations(tmp_path):
    p=tmp_path/"ingestion.db"
    import sqlite3
    with sqlite3.connect(p) as db:
        db.execute("CREATE TABLE notice_source_observations (fingerprint TEXT,source_name TEXT,source_url TEXT)")
        db.executemany("INSERT INTO notice_source_observations VALUES (?,?,?)",
                       [("a","DMO","url1"),("a","EKAP","url2"),("b","DMO","url3")])
    d=dedup_metrics(p)
    assert d["observations"]==3
    assert d["fingerprints_observed"]==2
    assert d["extra_observations"]==1
    assert d["multi_source_fingerprints"]==1


def test_requested_report_groups_are_separate_and_counted():
    rows=[
        {"key":"ekap","group":"national","report_group":"national_portals","public_access_status":"verified","adapter_implemented":False,"adapter_configured":False,"scan_status":"not_recorded","status":"runtime-configured"},
        {"key":"ushas","group":"agency","report_group":"ushas","public_access_status":"not_verified","adapter_implemented":False,"adapter_configured":False,"scan_status":"not_recorded","status":"catalog-only"},
        {"key":"dunya_eye","group":"private_eye_center","report_group":"independent_eye_centers","public_access_status":"not_verified","adapter_implemented":False,"adapter_configured":False,"scan_status":"not_recorded","status":"catalog-only"},
        {"key":"municipal","group":"municipal_hospital","report_group":"municipalities","public_access_status":"not_verified","adapter_implemented":False,"adapter_configured":False,"scan_status":"not_recorded","status":"catalog-only"},
    ]
    out=source_metrics(rows)
    assert out["by_report_group"]["national_portals"]["discovered"]==1
    assert out["by_report_group"]["ushas"]["discovered"]==1
    assert out["by_report_group"]["independent_eye_centers"]["discovered"]==1
    assert out["by_report_group"]["municipalities"]["discovered"]==1
    assert sum(v["discovered"] for v in out["by_report_group"].values())==4


def test_scan_failures_and_configured_unscanned_are_reported():
    rows=[
        {"key":"dmo","name":"DMO","group":"national","report_group":"national_portals","public_access_status":"verified","adapter_implemented":True,"adapter_configured":True,"scan_status":"success","status":"runtime-configured"},
        {"key":"bezmialem","name":"Bezmialem","group":"foundation_university_hospital","report_group":"foundation_universities","public_access_status":"verified","adapter_implemented":True,"adapter_configured":True,"scan_status":"error","scan_message":"DNS gaierror","latest_scan_at":"2026-11-29T12:00:00","url":"https://example.invalid","status":"runtime-configured"},
        {"key":"cubap","name":"CÜBAP","group":"university","report_group":"public_hospital_sources","public_access_status":"verified","adapter_implemented":True,"adapter_configured":True,"scan_status":"not_recorded","status":"runtime-configured"},
    ]
    out=source_metrics(rows)
    assert out["latest_scan_failed"]==1
    assert out["not_recorded"]==1
    assert out["failure_sources"][0]["message"]=="DNS gaierror"
    assert out["configured_unscanned"][0]["key"]=="cubap"
    assert out["by_report_group"]["foundation_universities"]["latest_scan_failed"]==1


def test_target_inventory_reconciles_promoted_targets(tmp_path):
    p=tmp_path/"targets.csv"
    p.write_text("target_id,registry_status,registry_key,candidate_url\n"
                 "bb_ankara,source_catalogued,ankara_municipal_purchase,https://example.org/list\n"
                 "bb_adana,target_only,,\n",encoding="utf-8")
    registry=[{"key":"ankara_municipal_purchase","url":"https://example.org/list"}]
    m=target_inventory_metrics(p,registry)
    assert m["targets_total"]==2
    assert m["source_catalogued"]==1
    assert m["target_only"]==1
    assert not m["missing_registry_reference"]
    assert not m["url_mismatch"]


def test_target_inventory_flags_missing_registry_key_and_url_mismatch(tmp_path):
    p=tmp_path/"targets.csv"
    p.write_text("target_id,registry_status,registry_key,candidate_url\n"
                 "bb_ankara,source_catalogued,ankara_municipal_purchase,https://wrong.example\n"
                 "bb_unknown,source_catalogued,missing_key,https://example.org/list\n",encoding="utf-8")
    registry=[{"key":"ankara_municipal_purchase","url":"https://example.org/list"}]
    m=target_inventory_metrics(p,registry)
    assert m["missing_registry_reference"]
    assert m["url_mismatch"]
