import ssl
import socket

from scripts.tls_source_probe import probe_host, probe_tls


def test_probe_host_reports_dns_failure_without_tls(monkeypatch):
    def fail_dns(*args, **kwargs):
        raise socket.gaierror(-2, "name or service not known")
    monkeypatch.setattr(socket, "getaddrinfo", fail_dns)
    result = probe_host("example.invalid")
    assert result["dns"]["status"] == "error"
    assert result["tls"] == []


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
    result = probe_tls("example.org", "192.0.2.1", "default", None)
    assert result["status"] == "success"
    assert result["negotiated_tls"] == "TLSv1.3"
    assert result["cipher"] == "TEST-CIPHER"


def test_probe_tls_reports_connection_error(monkeypatch):
    monkeypatch.setattr(socket, "create_connection", lambda address, timeout: (_ for _ in ()).throw(OSError("connection refused")))
    result = probe_tls("example.org", "192.0.2.1", "TLS1.2", ssl.TLSVersion.TLSv1_2)
    assert result["status"] == "error"
    assert "connection refused" in result["error"]
