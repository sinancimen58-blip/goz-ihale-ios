# Gözİhale source coverage audit

Run from the backend directory (or inside the API container to read its persisted ledger):

```bash
python scripts/source_coverage_audit.py
# production deployment executes this inside gozihale-api
```

The audit is metadata-only and makes no HTTP requests. The runtime allowlist is read from the process environment, then `backend/.env`, then the deployment setup defaults. The report separates:

- **catalog**: source exists in the registry
- **public access verified**: a source-specific public-access probe or live scan was recorded in the registry; this is not a bidding-access claim
- **adapter implemented**: a generic collector adapter kind is available in code for the source
- **adapter configured**: source is present in the live environment adapter configuration
- **runtime-configured**: source key is in the runtime allowlist
- **catalog-only**: source is not in the runtime allowlist
- **successful scan**: the latest ledger record is successful (reported separately)

The CLI reports keys missing from the registry and exits non-zero for that mismatch. It does not prove that a source adapter is constructed, that the page is publicly accessible, or that a scan succeeded. Verify those separately in `/api/sources`, `/api/scan-summary`, the scan ledger, and the official-source/live-collection workflow. Review endpoint, terms, access, rate limits, adapter fit and filtering before enabling any source. The Istanbul University Piyasa Araştırma portal is now included as a catalog-only discovery target (public listings include medical-material requests); its adapter and scan remain unverified. Kızılay is configured with the reviewed generic HTML adapter following a successful 28-link public smoke probe; production scan verification is pending the deployment run.

## Institution aliases and deduplication

A conservative, curated alias map is used for identity fingerprints, including the historical **Vakıf Gureba / Bezmialem** names and selected foundation-hospital name variants. The source observations and displayed institution names are retained; canonicalization is only for fallback identity matching. Parent-group aliases are not used to merge unrelated campuses or brands unless their equivalence is reviewed.

The audit columns do not imply that an institution is actively scanned. Only the live allowlist, configured adapter, latest ledger state and deployment evidence establish runtime coverage.

## 29 Kasım 2026 — yeni keşif

- **Bezmialem Vakıf Üniversitesi:** public tender-page/menu pattern verified; adapter and scan remain unverified.
- **Sivas Cumhuriyet Üniversitesi CÜBAP:** public purchase/approximate-cost announcement listing verified; no live scan.
- **Hacettepe Üniversitesi Hastaneleri:** public purchasing information page verified; it directs purchasing to EKAP rather than a separate notice list.
- **Çukurova Üniversitesi:** official archive link found, but direct page fetch was unreachable; status remains not_verified.
- **Türk Kızılay:** public smoke probe fetched 28 links; adapter is now configured for live deployment verification.

These four entries are catalogued and disabled. Public access is not equivalent to an active adapter or a successful scan.

## 29 Kasım 2026 — two additional public listings (PR validation pending)

- **Bezmialem Vakıf Üniversitesi:** the official purchasing-directorate public listing is at https://bezmialem.edu.tr/tr/Sayfalar/idari/satinalma-direktorlugu/ihaleler.aspx. It includes tender rows with linked notice details; generic HTML adapter probe is planned.
- **İstanbul Yeni Yüzyıl Üniversitesi:** https://ihale.yeniyuzyil.edu.tr/ exposes an official public e-ihale list and detail links; generic HTML adapter probe is planned. Documents requiring login or purchase are not fetched.

If PR #3 is merged, deployment configuration will explicitly add both source keys to the runtime allowlist. This is not yet a production scan success; CI and post-deploy scan/ledger evidence must establish it separately.
