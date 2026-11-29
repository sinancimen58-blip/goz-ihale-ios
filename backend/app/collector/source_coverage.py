"""Metadata-only source coverage audit; configured keys are not scan-success claims."""
import os
from pathlib import Path
from .live_config import VALUES
from .registry import list_sources

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"
KEY = "GOZ_IHALE_ENABLED_SOURCE_KEYS"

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

def runtime_keys():
    """Read configured keys from process env, backend/.env, then setup defaults."""
    raw = os.getenv(KEY)
    if raw is None:
        raw = _env_file_value(KEY)
    if raw is None:
        raw = VALUES.get(KEY, "")
    return tuple(key.strip() for key in raw.split(",") if key.strip())

def audit():
    sources = list_sources()
    by_key = {source.key: source for source in sources}
    active = set(runtime_keys())
    missing = sorted(active - by_key.keys())
    rows = []
    for source in sorted(sources, key=lambda item: (item.source_group, item.key)):
        rows.append({
            "key": source.key,
            "name": source.name,
            "group": source.source_group,
            "status": "runtime-configured" if source.key in active else "catalog-only",
            "url": source.url,
            "notes": source.notes,
        })
    return rows, missing
