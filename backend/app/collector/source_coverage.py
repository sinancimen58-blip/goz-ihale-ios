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
    """Read latest source statuses/messages from a local ledger, without network calls."""
    path = Path(_value("GOZ_IHALE_SCAN_DB", str(DEFAULT_SCAN_DB)))
    if not path.exists():
        return {}
    try:
        db = sqlite3.connect(f"file:{path.resolve()}?mode=ro", uri=True, timeout=1)
        try:
            tables = {row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            if "scan_runs" not in tables:
                return {}
            columns = {row[1] for row in db.execute("PRAGMA table_info(scan_runs)")}
            message_expr = "message" if "message" in columns else "NULL"
            rows = db.execute(f"SELECT source_key,status,finished_at,{message_expr} FROM scan_runs ORDER BY id DESC LIMIT 500").fetchall()
        finally:
            db.close()
    except (OSError, sqlite3.Error, ValueError):
        return {}
    result = {}
    for key, status, finished_at, message in rows:
        if key not in result:
            result[key] = {"scan_status": status, "latest_scan_at": finished_at, "scan_message": message}
    return result

# Stable reporting buckets for the requested nationwide source categories.
REPORT_GROUP_LABELS = {
    "national_portals": "EKAP / ilan.gov.tr / DMO / KİK / Resmî Gazete",
    "ushas": "USHAŞ",
    "tika": "TİKA",
    "presidency_admin": "Cumhurbaşkanlığı / idari birimler",
    "public_hospital_sources": "Kamu / şehir / üniversite hastaneleri",
    "municipalities": "Belediyeler",
    "kizilay": "Kızılay",
    "foundation_universities": "Vakıf üniversitesi hastaneleri",
    "private_hospitals": "Özel hastaneler / hastane grupları",
    "independent_eye_centers": "Bağımsız göz merkezleri",
    "other_agencies": "Diğer kamu kurumları",
    "international": "Uluslararası kaynaklar",
    "aggregators": "Aracı kataloglar (doğrulama için)",
}

NATIONAL_PORTAL_KEYS = {"ekap", "ilan", "dmo", "kik", "resmigazete"}
PRESIDENCY_KEYS = {"presidency_support"}
KIZILAY_KEYS = {"kizilay", "kizilay_logistics", "kizilay_supplier_portal"}
PUBLIC_HOSPITAL_KEYS = {"khgm_central", "khgm_central_notices", "khgm_supply"}
MUNICIPAL_KEYS = {"iett", "izmir_esrefpasa", "ankara_municipal_health", "municipal_health_procurement"}


def report_group_for(source):
    """Map registry entries to mutually exclusive reporting categories.

    These are reporting buckets, not a claim that every entry is an independently
    verified procurement portal. Verification/adapter/scan fields remain separate.
    """
    key = source.key
    group = source.source_group
    if key in NATIONAL_PORTAL_KEYS:
        return "national_portals"
    if key == "ushas":
        return "ushas"
    if key == "tika":
        return "tika"
    if key in PRESIDENCY_KEYS:
        return "presidency_admin"
    if key in KIZILAY_KEYS:
        return "kizilay"
    if key in MUNICIPAL_KEYS or group == "municipal_hospital":
        return "municipalities"
    if group == "foundation_university_hospital":
        return "foundation_universities"
    if group == "private_hospital_group":
        return "private_hospitals"
    if group == "private_eye_center":
        return "independent_eye_centers"
    if group in {"university_hospital", "university", "public_hospital", "city_hospital", "eye_hospital"} or key in PUBLIC_HOSPITAL_KEYS:
        return "public_hospital_sources"
    if group == "international":
        return "international"
    if group == "aggregator":
        return "aggregators"
    return "other_agencies"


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
            "report_group": report_group_for(source),
            "status": "runtime-configured" if source.key in active else "catalog-only",
            "public_access_status": source.public_access_status,
            "adapter_implemented": source.adapter_kind != "none",
            "adapter_kind": source.adapter_kind,
            "adapter_configured": source.key in implemented,
            "scan_status": scan.get("scan_status", "not_recorded"),
            "latest_scan_at": scan.get("latest_scan_at"),
            "scan_message": scan.get("scan_message"),
            "url": source.url,
            "notes": source.notes,
        })
    return rows, missing
