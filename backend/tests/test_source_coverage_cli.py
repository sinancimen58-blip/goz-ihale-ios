import os
import subprocess
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[1]
BASELINE = "khgm_central_notices,dmo,pau_hospital_purchase,kizilay"

def test_source_coverage_audit_cli_runs_from_backend_directory():
    env = os.environ.copy()
    env["GOZ_IHALE_ENABLED_SOURCE_KEYS"] = BASELINE
    result = subprocess.run(
        [sys.executable, "scripts/source_coverage_audit.py"],
        cwd=BACKEND,
        capture_output=True,
        text=True,
        check=False,
        env=env,
    )
    assert result.returncode == 0, result.stderr
    assert "Runtime-configured: 4" in result.stdout
    assert "Catalog-only:" in result.stdout
    assert "does not prove successful scans" in result.stdout
