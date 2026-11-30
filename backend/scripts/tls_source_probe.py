#!/usr/bin/env python3
"""Non-invasive DNS/TLS diagnostics for two blocked procurement sources."""
from __future__ import annotations

import os
import platform
import socket
import ssl
import sys

HOSTS = ("ekap.kik.gov.tr", "bezmialem.edu.tr")
TLS_MODES = (
    ("default", None),
    ("TLS1.2", ssl.TLSVersion.TLSv1_2),
    ("TLS1.3", ssl.TLSVersion.TLSv1_3),
)
TIMEOUT_SECONDS = 5


def resolve_host(host: str):
    try:
        infos = socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)
        addresses = sorted({info[4][0] for info in infos})
        return {"status": "success", "addresses": addresses}
    except OSError as exc:
        return {"status": "error", "error": f"{type(exc).__name__}: {str(exc)[:160]}"}


def probe_tls(host: str, address: str, mode: str, version):
    try:
        context = ssl.create_default_context()
        if version is not None:
            context.minimum_version = version
            context.maximum_version = version
        with socket.create_connection((address, 443), timeout=TIMEOUT_SECONDS) as raw:
            with context.wrap_socket(raw, server_hostname=host) as tls:
                cipher = tls.cipher()
                return {
                    "mode": mode,
                    "status": "success",
                    "negotiated_tls": tls.version(),
                    "cipher": cipher[0] if cipher else None,
                }
    except (ssl.SSLError, OSError, ValueError) as exc:
        return {"mode": mode, "status": "error", "error": f"{type(exc).__name__}: {str(exc)[:160]}"}


def probe_host(host: str):
    dns = resolve_host(host)
    report = {"host": host, "dns": dns, "tls": []}
    if dns["status"] != "success":
        return report
    for mode, version in TLS_MODES:
        attempts = [probe_tls(host, address, mode, version) for address in dns["addresses"]]
        success = next((item for item in attempts if item["status"] == "success"), None)
        report["tls"].append(success or attempts[0])
    return report


def main():
    proxy_present = any(os.environ.get(name) for name in ("HTTPS_PROXY", "https_proxy", "HTTP_PROXY", "http_proxy"))
    print(f"Runtime: Python={sys.version.split()[0]} OpenSSL={ssl.OPENSSL_VERSION} OS={platform.platform()} proxy_env_present={proxy_present}")
    for host in HOSTS:
        report = probe_host(host)
        print(report)


if __name__ == "__main__":
    main()
