"""Metadata-only source coverage audit. Runtime allowlist is distinct from registry."""
from .live_config import VALUES
from .registry import list_sources

def runtime_keys():
    raw = VALUES.get("GOZ_IHALE_ENABLED_SOURCE_KEYS", "")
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
