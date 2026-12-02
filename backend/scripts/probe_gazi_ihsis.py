#!/usr/bin/env python3
"""Read-only public-listing probe for Gazi University's IHSIS hospital portal."""
from __future__ import annotations

import re
import sys
import unicodedata
from html import unescape
from urllib.parse import urlparse
from urllib.request import Request, urlopen

URL = "https://ihsis.gazi.edu.tr/"
TIMEOUT_SECONDS = 20
MAX_BYTES = 8 * 1024 * 1024


def normalize(value: str) -> str:
    decomposed = unicodedata.normalize("NFKD", unescape(value).casefold().replace("ı", "i"))
    ascii_text = decomposed.encode("ascii", "ignore").decode("ascii")
    return " ".join(re.sub(r"<[^>]+>", " ", ascii_text).split()).casefold()


def validate_listing(html: str) -> dict[str, list[str]]:
    normalized = normalize(html)
    structure = [marker for marker in ("ihale ilan sayfasi", "ilan dosyasi", "sartname dosyasi") if marker in normalized]
    eye_markers = [marker for marker in ("goz poliklinik", "goz polikinligi", "goz hastaliklari") if marker in normalized]
    notice_markers = [marker for marker in ("2026/16527", "2026/16520", "2026/16509", "2026/16475") if marker in normalized]
    if len(structure) < 2:
        raise ValueError("Expected IHSIS tender-list structure markers were not found")
    if not eye_markers:
        raise ValueError("No eye-clinic listing marker was found")
    if not notice_markers:
        raise ValueError("No dated 2026 eye-related notice reference was found")
    return {"structure": structure, "eye": eye_markers, "notices": notice_markers}


def main() -> int:
    request = Request(
        URL,
        headers={"User-Agent": "GozIhale-ReadOnly-SourceProbe/1.0"},
    )
    try:
        with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            status = getattr(response, "status", 200)
            final_url = response.geturl()
            content_type = response.headers.get_content_type()
            charset = response.headers.get_content_charset()
            body = response.read(MAX_BYTES + 1)
        if not charset:
            meta = re.search(rb"charset\s*=\s*[\"']?([A-Za-z0-9._-]+)", body[:4096], re.IGNORECASE)
            charset = meta.group(1).decode("ascii") if meta else "utf-8"
        if status != 200:
            raise ValueError(f"Unexpected HTTP status: {status}")
        if urlparse(final_url).hostname != "ihsis.gazi.edu.tr":
            raise ValueError(f"Unexpected final host: {urlparse(final_url).hostname}")
        if content_type != "text/html":
            raise ValueError(f"Unexpected content type: {content_type}")
        if len(body) > MAX_BYTES:
            raise ValueError("Listing response exceeded the 8 MiB safety limit")
        html = body.decode(charset, errors="replace")
        markers = validate_listing(html)
        print(
            "Gazi IHSIS public listing probe OK: "
            f"http={status}; bytes={len(body)}; charset={charset}; "
            f"eye_markers={','.join(markers['eye'])}; "
            f"notice_markers={','.join(markers['notices'])}"
        )
        return 0
    except Exception as exc:
        print(f"Gazi IHSIS public listing probe failed: {type(exc).__name__}: {str(exc)[:240]}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
