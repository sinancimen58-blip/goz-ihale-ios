# Procurement source discovery target backlog (30 November 2026)

This is a **target-institution backlog**, not a source registry. These 30 metropolitan municipality targets and 8 private hospital/eye-care targets do not increase the discovered-source KPI until a real purchasing channel has been located and verified.

- `registry_status=target_only`: no stable, independently verified purchasing portal is recorded for this target.
- `candidate_url`: a lead only, not a public-access claim. Review the URL and record evidence before promotion to the source registry.
- `url_status`: `not_located`, `timeout`, or `single_notice_only` describes current discovery evidence and is not adapter status.
- Search the target's official purchasing/contracting page and cross-check EKAP where applicable. Do not infer endpoints from general homepages or enable adapters without a listing-page probe.
- Keep target counts separate from source-portal KPIs and production scan ledger.

Inventory includes 30 metropolitan municipality health/medical purchasing targets, five private hospital groups, and three independent eye-care chains. Four municipality targets (Ankara, Kahramanmaraş, Bursa and Mersin) have since been promoted to `source_catalogued` with a registry key and verified public-listing URL. This does not imply adapter or ophthalmology-item coverage. The remaining 26 municipality targets and all eight private/independent targets are still target-only.


## Reconciliation rules

- Add `registry_key` when a target is promoted to `source_catalogued`; it must match a source key in `backend/app/collector/registry.py`.
- `candidate_url` must match the canonical URL in that registry entry. This link is a reconciliation check, not an adapter or scan claim.
- The coverage KPI report now shows total targets, promoted targets, target-only targets and reference mismatches separately from source KPIs.
