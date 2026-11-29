# Gözİhale source coverage audit

Run from the backend directory:

```bash
python scripts/source_coverage_audit.py
```

The audit is deliberately metadata-only and does not make HTTP requests. It separates:

- **runtime-configured**: a key in the deployment's reviewed source allowlist
- **catalog-only**: a source in the registry but not enabled for runtime collection

Neither status means a scan succeeded. Confirm scan health, fetched/relevant/new counts and timestamps in the source scan ledger or the live-collection workflow. The CLI exits non-zero if a runtime key is missing from the source registry. Do not expand the production allowlist without reviewing the endpoint, access conditions, rate limits, adapter fit and relevant-notice filtering.
