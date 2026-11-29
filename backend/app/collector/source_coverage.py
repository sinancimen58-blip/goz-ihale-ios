"""Source coverage audit: config, adapter declarations, and local scan-ledger state."""
import os
import sqlite3
from pathlib import Path
from .live_config import VALUES
from .registry import list_sources

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"
KEY = "GOZ_IHALE_ENABLED_SOURCE_KEYS"
HTML_KEY = "GOZ_IHALE_HTML_SOURCE_KEYS"
DEFAULT_SCAN_DB = Path(__file__).resolve().parents[2] / "scan_runs.db"

def _env_file_value(key: str):
    if not ENV_FILE.exists():
        return None
    for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        if name.strip() == key:
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
                value = value[1:-1]
            return value
    return None

def _value(key: str, default: str = ""):
    raw = os.getenv(key)
    if raw is None:
        raw = _env_file_value(key)
    return raw if raw is not None else default

def runtime_keys():
    """Read configured keys from process env, backend/.env, then setup defaults."""
    raw = _value(KEY, VALUES.get(KEY, ""))
    return tuple(key.strip() for key in raw.split(",") if key.strip())

def adapter_keys():
    html = {key.strip() for key in _value(HTML_KEY, VALUES.get(HTML_KEY, "")).split(",") if key.strip()}
    rss = set()
    for source in list_sources():
        env_key = "GOZ_IHALE_FEED_" + source.key.upper().replace("-", "_")
        if _value(env_key, "").strip():
            rss.add(source.key)
    return html | rss

def latest_scans():
    """Read latest source statuses from a local scan ledger, without creating a DB or making network calls."""
    path = Path(_value("GOZ_IHALE_SCAN_DB", str(DEFAULT_SCAN_DB)))
    if not path.exists():
        return {}
    try:
        db = sqlite3.connect(f"file:{path.resolve()}?mode=ro", uri=True, timeout=1)
        try:
            tables = {row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            if "scan_runs" not in tables:
                return {}
            rows = db.execute("SELECT source_key,status,finished_at FROM scan_runs ORDER BY id DESC LIMIT 500").fetchall()
        finally:
            db.close()
    except (OSError, sqlite3.Error, ValueError):
        return {}
    result = {}
    for key, status, finished_at in rows:
        if key not in result:
            result[key] = {"scan_status": status, "latest_scan_at": finished_at}
    return result

def audit():
    sources = list_sources()
    by_key = {source.key: source for source in sources}
    active = set(runtime_keys())
    implemented = set(adapter_keys())
    scans = latest_scans()
    missing = sorted(active - by_key.keys())
    rows = []
    for source in sorted(sources, key=lambda item: (item.source_group, item.key)):
        scan = scans.get(source.key, {})
        rows.append({
            "key": source.key,
            "name": source.name,
            "group": source.source_group,
            "status": "runtime-configured" if source.key in active else "catalog-only",
            "public_access_status": source.public_access_status,
            "adapter_implemented": source.adapter_kind != "none",
            "adapter_kind": source.adapter_kind,
            "adapter_configured": source.key in implemented,
            "scan_status": scan.get("scan_status", "not_recorded"),
            "latest_scan_at": scan.get("latest_scan_at"),
            "url": source.url,
            "notes": source.notes,
        })
    return rows, missing
