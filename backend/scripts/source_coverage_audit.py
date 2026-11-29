#!/usr/bin/env python3
"""Audit runtime source allowlist against the source registry without network access."""
from pathlib import Path
import sys

BACKEND_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_DIR))

from app.collector.source_coverage import audit, runtime_keys

def main():
    rows, missing = audit()
    print("GozIhale source coverage audit (metadata only; no network requests)")
    print("Runtime configured keys:", ", ".join(runtime_keys()) or "(none)")
    if missing:
        print("ERROR: runtime keys missing from registry:", ", ".join(missing))
    print()
    print("| Key | Group | Status | Name |")
    print("|---|---|---|---|")
    for row in rows:
        print(f"| {row['key']} | {row['group']} | {row['status']} | {row['name']} |")
    print()
    print(f"Runtime-configured: {sum(row['status'] == 'runtime-configured' for row in rows)}")
    print(f"Catalog-only: {sum(row['status'] == 'catalog-only' for row in rows)}")
    print("This audit does not prove successful scans; use scan ledger and live workflow evidence.")
    return 2 if missing else 0

if __name__ == "__main__":
    raise SystemExit(main())
