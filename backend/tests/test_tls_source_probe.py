import ssl
import socket
from urllib.error import HTTPError
from urllib.request import ProxyHandler

import scripts.tls_source_probe as probe


def test_probe_host_reports_dns_failure_and_still_checks_http_modes(monkeypatch):
    def fail_dns(*args, **kwargs):
        raise socket.gaierror(-2, "name or service not known")

    monkeypatch.setattr(socket, "getaddrinfo", fail_dns)
    monkeypatch.setattr(
        probe,
        "probe_http",
        lambda url, mode: {"mode": mode, "status": "error"},
    )
    result = probe.probe_host("example.invalid")
    assert result["dns"]["status"] == "error"
    assert result["tls"] == []
    assert [item["mode"] for item in result["http"]] == ["environment", "direct"]


def test_probe_tls_reports_negotiated_protocol_and_cipher(monkeypatch):
    class FakeRaw:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    class FakeTLS:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def version(self):
            return "TLSv1.3"

        def cipher(self):
            return ("TEST-CIPHER", "TLSv1.3", 256)

    class FakeContext:
        minimum_version = None
        maximum_version = None

        def wrap_socket(self, raw, server_hostname):
            assert server_hostname == "example.org"
            return FakeTLS()

    monkeypatch.setattr(ssl, "create_default_context", lambda: FakeContext())
    monkeypatch.setattr(socket, "create_connection", lambda address, timeout: FakeRaw())
    result = probe.probe_tls("example.org", "8.8.8.8", "default", None)
    assert result["status"] == "success"
    assert result["negotiated_tls"] == "TLSv1.3"
    assert result["cipher"] == "TEST-CIPHER"


def test_probe_tls_reports_connection_error(monkeypatch):
    monkeypatch.setattr(
        socket,
        "create_connection",
        lambda address, timeout: (_ for _ in ()).throw(OSError("connection refused")),
    )
    result = probe.probe_tls("example.org", "8.8.8.8", "TLS1.2", ssl.TLSVersion.TLSv1_2)
    assert result["status"] == "error"
    assert "connection refused" in result["error"]


def test_probe_http_direct_mode_disables_proxy(monkeypatch):
    captured = {}

    class FakeResponse:
        status = 200

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self, size):
            assert size == 1024
            return b"ok"

    class FakeOpener:
        def open(self, request, timeout):
            assert request.full_url == "https://example.org/"
            assert timeout == probe.TIMEOUT_SECONDS
            return FakeResponse()

    def fake_build_opener(*handlers):
        captured["handlers"] = handlers
        return FakeOpener()

    monkeypatch.setattr(probe, "build_opener", fake_build_opener)
    result = probe.probe_http("https://example.org/", "direct")
    assert any(isinstance(handler, ProxyHandler) for handler in captured["handlers"])
    assert result == {
        "mode": "direct",
        "status": "http_response",
        "http_status": 200,
        "bytes_read": 2,
    }


def test_probe_http_reports_http_status_without_following_redirect(monkeypatch):
    class FakeOpener:
        def open(self, request, timeout):
            raise HTTPError(request.full_url, 302, "redirect", {}, None)

    monkeypatch.setattr(probe, "build_opener", lambda *handlers: FakeOpener())
    result = probe.probe_http("https://example.org/", "environment")
    assert result["status"] == "http_response"
    assert result["http_status"] == 302

def test_probe_bezmialem_link_hosts_reports_each_navigation_subdomain(monkeypatch):
    calls = []

    def fake_resolve(host):
        calls.append(host)
        return {"status": "error", "addresses": [], "attempts": []}

    monkeypatch.setattr(probe, "resolve_host", fake_resolve)
    results = probe.probe_bezmialem_link_hosts()
    assert len(results) == len(probe.BEZMIALEM_LINK_HOSTS)
    assert calls == list(probe.BEZMIALEM_LINK_HOSTS)
    assert all(item["dns"]["status"] == "error" for item in results)
