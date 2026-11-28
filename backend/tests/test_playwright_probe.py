import importlib.util
from pathlib import Path
import pytest

SCRIPT = Path(__file__).parents[1] / "scripts" / "playwright_probe.py"
spec = importlib.util.spec_from_file_location("playwright_probe", SCRIPT)
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)


@pytest.mark.parametrize("url", [
    "http://example.gov.tr",
    "https://user:pass@example.gov.tr",
    "https://localhost",
    "https://127.0.0.1",
])
def test_rejects_invalid_or_private_urls(url):
    with pytest.raises(ValueError):
        probe.validate_url(url)


def test_accepts_https_public_host(monkeypatch):
    monkeypatch.setattr(probe.socket, "getaddrinfo", lambda *a, **k: [
        (2, 1, 6, "", ("8.8.8.8", 443))
    ])
    probe.validate_url("https://example.gov.tr/notices")
