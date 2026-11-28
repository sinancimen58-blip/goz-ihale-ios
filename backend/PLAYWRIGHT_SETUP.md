# Playwright public-page helper

This optional helper inspects explicitly supplied public HTTPS pages rendered with Chromium.
It is for source discovery and adapter development—not bypassing access controls.

## Install
```bash
cd backend
python3 -m pip install playwright
python3 -m playwright install chromium
```
On Linux, install Playwright's browser dependencies with `python3 -m playwright install --with-deps chromium`
when supported by the environment.

## Run
```bash
python3 scripts/playwright_probe.py https://example.gov.tr/notices
```

Output is JSON containing the page title, limited visible text and up to 300 links.
Do not point it at login pages, private data, CAPTCHA/challenge pages, or endpoints
whose terms prohibit automated access. If a site blocks access, stop and use its
official alternative/API or manual review. This helper is not connected to live
production collection until a source-specific adapter is reviewed and tested.
