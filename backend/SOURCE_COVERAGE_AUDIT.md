# Gözİhale source coverage audit

Run from the backend directory (or inside the API container to read its persisted ledger):

```bash
python scripts/source_coverage_audit.py
# production deployment executes this inside gozihale-api
```

The audit is metadata-only and makes no HTTP requests. The runtime allowlist is read from the process environment, then `backend/.env`, then the deployment setup defaults. It separates:

- **runtime-configured**: a key present in the source allowlist
- **catalog-only**: a registry entry not in the allowlist

The CLI reports keys missing from the registry and exits non-zero for that mismatch. It does not prove that a source adapter is constructed, that the page is publicly accessible, or that a scan succeeded. Verify those separately in `/api/sources`, `/api/scan-summary`, the scan ledger, and the official-source/live-collection workflow. Review endpoint, terms, access, rate limits, adapter fit and filtering before enabling any source. The Istanbul University Piyasa Araştırma portal is now included as a catalog-only discovery target (public listings include medical-material requests); its adapter and scan remain unverified.
