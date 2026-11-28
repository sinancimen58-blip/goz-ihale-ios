"""Optional Playwright helper for JS-rendered public notice pages.

This is a discovery tool, not yet production collection. It uses explicit HTTPS
URLs, rejects non-public host addresses, and does not bypass challenges or access
controls. Browser requests to non-public IP destinations are blocked.
"""
from __future__ import annotations

import argparse
import asyncio
import ipaddress
import json
import socket
from urllib.parse import urlparse


def validate_url(url: str) -> None:
    parsed = urlparse(url)
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("Only public HTTPS URLs without embedded credentials are allowed.")
    host = parsed.hostname
    try:
        addresses = {entry[4][0] for entry in socket.getaddrinfo(host, parsed.port or 443)}
    except socket.gaierror as exc:
        raise ValueError("Hostname could not be resolved.") from exc
    if not addresses or any(not ipaddress.ip_address(addr).is_global for addr in addresses):
        raise ValueError("Non-public IP destinations are blocked.")


async def inspect(url: str, timeout_ms: int = 20000) -> dict:
    validate_url(url)
    from playwright.async_api import async_playwright

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        try:
            page = await browser.new_page()
            async def guard(route):
                try:
                    validate_url(route.request.url)
                    await route.continue_()
                except Exception:
                    await route.abort()
            await page.route("**/*", guard)
            await page.goto(url, wait_until="domcontentloaded", timeout=timeout_ms)
            await page.wait_for_timeout(1500)
            title = await page.title()
            text = await page.locator("body").inner_text(timeout=5000)
            links = await page.locator("a[href]").evaluate_all(
                "(els) => els.slice(0, 300).map(a => ({text:(a.innerText||a.textContent||'').trim(), href:a.href}))"
            )
            return {"url": url, "title": title, "text": text[:20000], "links": links}
        finally:
            await browser.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect a public JS-rendered listing page.")
    parser.add_argument("url", help="Explicit public HTTPS page URL")
    parser.add_argument("--timeout-ms", type=int, default=20000)
    args = parser.parse_args()
    result = asyncio.run(inspect(args.url, args.timeout_ms))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
