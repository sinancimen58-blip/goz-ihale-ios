#!/usr/bin/env python3
"""Audit runtime source allowlist against registry and optional local scan ledger."""
from pathlib import Path
import sys

BACKEND_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_DIR))

from app.collector.source_coverage import audit, runtime_keys

def main():
    rows, missing = audit()
    print("GozIhale source coverage audit (metadata and local ledger only; no network requests)")
    print("Runtime configured keys:", ", ".join(runtime_keys()) or "(none)")
    if missing:
        print("ERROR: runtime keys missing from registry:", ", ".join(missing))
    print()
    print("| Key | Group | Config | Adapter | Latest scan | Scan time | Name |")
    print("|---|---|---|---|---|---|---|")
    for row in rows:
        adapter = "configured" if row["adapter_configured"] else "not configured"
        scanned = row["scan_status"]
        when = row["latest_scan_at"] or "—"
        print(f"| {row['key']} | {row['group']} | {row['status']} | {adapter} | {scanned} | {when} | {row['name']} |")
    print()
    print(f"Runtime-configured: {sum(row['status'] == 'runtime-configured' for row in rows)}")
    print(f"Adapter-configured: {sum(row['adapter_configured'] for row in rows)}")
    print(f"Catalog-only: {sum(row['status'] == 'catalog-only' for row in rows)}")
    print(f"Latest scan successful: {sum(row['scan_status'] in {'success','success_empty'} for row in rows)}")
    print("This audit does not prove successful scans or production state; use deployment health and production scan evidence.")
    return 2 if missing else 0

if __name__ == "__main__":
    raise SystemExit(main())
