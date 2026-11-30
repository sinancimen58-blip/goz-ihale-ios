#!/usr/bin/env python3
"""Report source-coverage and independently reviewed notice-detection KPIs.

This report is local/metadata-only; it does not contact procurement websites.
"""
from __future__ import annotations
import argparse, csv, json, os, sqlite3
from pathlib import Path
from app.collector.source_coverage import audit

BACKEND_DIR = Path(__file__).resolve().parents[1]
DEFAULT_BENCHMARK = BACKEND_DIR / "data" / "notice_recall_benchmark.csv"
DEFAULT_INGEST_DB = Path(os.getenv("GOZ_IHALE_INGEST_DB", str(BACKEND_DIR / "ingestion.db")))

def pct(n, d):
    return None if not d else round(100.0 * n / d, 2)

def source_metrics(rows):
    success_statuses={"success","success_empty"}
    def blank():
        return {"discovered":0,"public_verified":0,"adapter_implemented":0,
                "adapter_configured":0,"latest_scan_success":0,
                "latest_scan_failed":0,"not_recorded":0}
    total=len(rows)
    verified=sum(r["public_access_status"]=="verified" for r in rows)
    implemented=sum(bool(r["adapter_implemented"]) for r in rows)
    configured=sum(bool(r["adapter_configured"]) for r in rows)
    successful=sum(r["scan_status"] in success_statuses for r in rows)
    failed=sum(r["scan_status"] not in success_statuses and r["scan_status"]!="not_recorded" for r in rows)
    not_recorded=sum(r["scan_status"]=="not_recorded" for r in rows)
    result={"discovered":total,"public_verified":verified,"adapter_implemented":implemented,
            "adapter_configured":configured,"latest_scan_success":successful,
            "latest_scan_failed":failed,"not_recorded":not_recorded,
            "catalog_only":sum(r["status"]=="catalog-only" for r in rows)}
    groups={}
    report_groups={}
    for r in rows:
        g=groups.setdefault(r["group"],blank())
        rg=report_groups.setdefault(r.get("report_group",r["group"]),blank())
        values={"discovered":1,"public_verified":int(r["public_access_status"]=="verified"),
                "adapter_implemented":int(bool(r["adapter_implemented"])),
                "adapter_configured":int(bool(r["adapter_configured"])),
                "latest_scan_success":int(r["scan_status"] in success_statuses),
                "latest_scan_failed":int(r["scan_status"] not in success_statuses and r["scan_status"]!="not_recorded"),
                "not_recorded":int(r["scan_status"]=="not_recorded")}
        for k,v in values.items():
            g[k]+=v
            rg[k]+=v
    result["by_group"]=groups
    result["by_report_group"]=report_groups
    result["failure_sources"]=[{"key":r.get("key"),"name":r.get("name"),"group":r.get("report_group",r.get("group")),
                               "status":r["scan_status"],"finished_at":r.get("latest_scan_at"),
                               "message":r.get("scan_message"),"url":r.get("url")}
                              for r in rows if r["scan_status"] not in success_statuses and r["scan_status"]!="not_recorded"]
    result["configured_unscanned"]=[{"key":r.get("key"),"name":r.get("name"),"group":r.get("report_group",r.get("group")),"url":r.get("url")}
                                    for r in rows if r.get("status")=="runtime-configured" and r["scan_status"]=="not_recorded"]
    return result

def _bool(value, field, row_number):
    normalized=str(value or "").strip().casefold()
    if normalized in {"1","true","yes","y"}: return True
    if normalized in {"0","false","no","n"}: return False
    raise ValueError(f"benchmark row {row_number}: {field} must be true/false")

def benchmark_metrics(path):
    rows=[]
    if not Path(path).exists():
        return {"reviewed_records":0,"capture_recall":None,"end_to_end_recall":None,
                "precision":None,"tp_capture":0,"tp_end_to_end":0,"fn_capture":0,
                "fn_end_to_end":0,"fp":0,"tn":0,"warning":"benchmark file missing"}
    with open(path,encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f)
        required={"reference_id","source_key","manual_relevant","detected","system_relevant"}
        if not required <= set(reader.fieldnames or []):
            raise ValueError("benchmark CSV requires: "+", ".join(sorted(required)))
        for row_number,row in enumerate(reader,start=2):
            if not row.get("reference_id","").strip(): continue
            manual=_bool(row.get("manual_relevant"),"manual_relevant",row_number)
            detected=_bool(row.get("detected"),"detected",row_number)
            system=_bool(row.get("system_relevant"),"system_relevant",row_number)
            if system and not detected:
                raise ValueError(f"benchmark row {row_number}: system_relevant cannot be true when detected is false")
            rows.append((manual,detected,system))
    relevant=sum(m for m,_,_ in rows)
    capture_tp=sum(m and d for m,d,_ in rows)
    pipeline_tp=sum(m and s for m,_,s in rows)
    system_positive=sum(s for _,_,s in rows)
    fp=sum((not m) and s for m,_,s in rows)
    tn=sum((not m) and (not s) for m,_,s in rows)
    return {"reviewed_records":len(rows),"capture_recall":pct(capture_tp,relevant),
            "end_to_end_recall":pct(pipeline_tp,relevant),"precision":pct(pipeline_tp,system_positive),
            "tp_capture":capture_tp,"tp_end_to_end":pipeline_tp,"fn_capture":relevant-capture_tp,
            "fn_end_to_end":relevant-pipeline_tp,"fp":fp,"tn":tn,
            "warning":None if rows else "benchmark empty; recall/precision not yet measurable"}

def dedup_metrics(path):
    if not Path(path).exists():
        return {"db_available":False,"observations":None,"fingerprints_observed":None,
                "extra_observations":None,"multi_source_fingerprints":None}
    try:
        db=sqlite3.connect(f"file:{Path(path).resolve()}?mode=ro",uri=True,timeout=1)
        try:
            tables={r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            if "notice_source_observations" not in tables:
                return {"db_available":True,"observations":0,"fingerprints_observed":0,
                        "extra_observations":0,"multi_source_fingerprints":0}
            observations,fp_count=db.execute("SELECT COUNT(*),COUNT(DISTINCT fingerprint) FROM notice_source_observations").fetchone()
            multi=db.execute("SELECT COUNT(*) FROM (SELECT fingerprint FROM notice_source_observations GROUP BY fingerprint HAVING COUNT(DISTINCT source_name)>1)").fetchone()[0]
        finally: db.close()
    except (OSError,sqlite3.Error,ValueError):
        return {"db_available":False,"observations":None,"fingerprints_observed":None,
                "extra_observations":None,"multi_source_fingerprints":None}
    return {"db_available":True,"observations":observations,"fingerprints_observed":fp_count,
            "extra_observations":max(0,observations-fp_count),"multi_source_fingerprints":multi,
            "note":"Extra observation count is an estimate of cross-source consolidation in the current observation table, not a historical rejected-duplicate rate."}


DEFAULT_TARGET_INVENTORY = BACKEND_DIR / "data" / "procurement_target_inventory.csv"


def target_inventory_metrics(path, registry_rows):
    """Reconcile institution targets promoted into the source registry."""
    if not Path(path).exists():
        return {"targets_total": 0, "source_catalogued": 0, "target_only": 0,
                "missing_registry_reference": [], "url_mismatch": [],
                "warning": "target inventory missing"}
    registry = {row["key"]: row for row in registry_rows}
    with open(path, encoding="utf-8-sig", newline="") as f:
        targets = list(csv.DictReader(f))
    promoted = [row for row in targets if row.get("registry_status") == "source_catalogued"]
    target_only = [row for row in targets if row.get("registry_status") == "target_only"]
    missing = []
    mismatches = []
    for row in targets:
        key = (row.get("registry_key") or "").strip()
        if row.get("registry_status") == "source_catalogued" and not key:
            missing.append(row.get("target_id", "unknown") + ": missing registry_key")
        if key and key not in registry:
            missing.append(row.get("target_id", "unknown") + ": unknown registry_key=" + key)
        elif key:
            canonical = registry[key].get("url") or ""
            candidate = (row.get("candidate_url") or "").strip()
            if candidate and canonical and candidate != canonical:
                mismatches.append(row.get("target_id", "unknown") + ": URL differs from registry")
            if row.get("registry_status") != "source_catalogued":
                missing.append(row.get("target_id", "unknown") + ": registry_key present but status not promoted")
    return {"targets_total": len(targets), "source_catalogued": len(promoted),
            "target_only": len(target_only), "missing_registry_reference": missing,
            "url_mismatch": mismatches,
            "warning": None if not missing and not mismatches else "target/source registry reconciliation issues"}

def report(benchmark_path=DEFAULT_BENCHMARK,ingestion_db=DEFAULT_INGEST_DB,target_inventory=DEFAULT_TARGET_INVENTORY):
    rows,missing=audit()
    return {"source_coverage":source_metrics(rows),"unregistered_runtime_keys":missing,
            "benchmark":benchmark_metrics(benchmark_path),"dedup":dedup_metrics(ingestion_db),
            "target_inventory":target_inventory_metrics(target_inventory,rows)}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--benchmark",default=str(DEFAULT_BENCHMARK))
    parser.add_argument("--ingestion-db",default=str(DEFAULT_INGEST_DB))
    parser.add_argument("--target-inventory",default=str(DEFAULT_TARGET_INVENTORY))
    parser.add_argument("--json",action="store_true",help="emit structured JSON")
    args=parser.parse_args()
    data=report(args.benchmark,args.ingestion_db,args.target_inventory)
    if args.json:
        print(json.dumps(data,ensure_ascii=False,indent=2))
        return 2 if data["unregistered_runtime_keys"] else 0
    s=data["source_coverage"]
    print("Gözİhale coverage KPI report — local registry/ledger only")
    print(f"Discovered: {s['discovered']} | Public verified: {s['public_verified']} | Adapter implemented: {s['adapter_implemented']} | Configured: {s['adapter_configured']} | Latest scan successful: {s['latest_scan_success']} | Catalog-only: {s['catalog_only']}")
    print("\nBy requested source category:")
    for group,counts in sorted(s["by_report_group"].items()):
        print(f"  {group}: "+", ".join(f"{k}={v}" for k,v in counts.items()))
    print(f"\nRecorded failures: {s['latest_scan_failed']} | not recorded: {s['not_recorded']} | configured but unscanned: {len(s['configured_unscanned'])}")
    for item in s["failure_sources"]:
        print(f"  FAIL {item['key']} ({item['status']}): {item['message'] or 'no failure message recorded'}")
    for item in s["configured_unscanned"]:
        print(f"  UNRECORDED {item['key']}: configured but no scan-ledger entry")
    print("\nLegacy registry groups:")
    for group,counts in sorted(s["by_group"].items()):
        print(f"  {group}: "+", ".join(f"{k}={v}" for k,v in counts.items()))
    b=data["benchmark"]
    print(f"\nBenchmark: reviewed={b['reviewed_records']} | capture recall={b['capture_recall']}% | end-to-end recall={b['end_to_end_recall']}% | precision={b['precision']}%")
    if b["warning"]: print("  "+b["warning"])
    t=data["target_inventory"]
    print(f\"\\nTarget inventory: total={t['targets_total']} | source-catalogued={t['source_catalogued']} | target-only={t['target_only']} | reference issues={len(t['missing_registry_reference'])+len(t['url_mismatch'])}\")
    for issue in t['missing_registry_reference']+t['url_mismatch']:
        print(\"  TARGET ISSUE: \"+issue)
    d=data[\"dedup\"]
    print(f"\nDedup observations: {d['observations']} | fingerprints observed: {d['fingerprints_observed']} | extra observations: {d['extra_observations']} | multi-source fingerprints: {d['multi_source_fingerprints']}")
    if d.get("note"): print("  "+d["note"])
    if data["unregistered_runtime_keys"]: print("ERROR: runtime keys missing from registry:",data["unregistered_runtime_keys"])
    print("\nCounts describe the current local metadata/ledger; production requires deployment evidence.")
    return 2 if data["unregistered_runtime_keys"] else 0

if __name__=="__main__":
    raise SystemExit(main())
