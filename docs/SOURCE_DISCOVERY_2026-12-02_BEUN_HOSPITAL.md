# Official source discovery — Zonguldak Bülent Ecevit University Hospital (2026-12-02)

## Summary

Add one official hospital e-purchasing endpoint as a **catalog-only, unverified** source. This is not a verified public listing. No adapter, runtime allowlist entry, production scan or notice-ingestion behavior is added.

## Official evidence

- Hospital homepage: https://hastane.beun.edu.tr/
- The official homepage's Kurumsal navigation lists **E-Satınalma İhale İlanları** and links to:
  https://hastaneweb.beun.edu.tr/HbysWeb/ESatinAlma/Ihaleler.aspx
- The same hospital homepage lists **Göz Hastalıkları** among its clinical departments.
- The linked e-purchasing destination could not be retrieved in the public web check on 2026-12-02. No notice rows, date fields, pagination controls, attachment links, authentication boundary or recurring-feed behavior were verified.

The homepage proves that the hospital advertises an e-purchasing/tender portal. It does **not** prove that the linked destination exposes a public, repeatable procurement listing. Do not mark public access as verified and do not implement an adapter until the endpoint can be inspected.

## Classification

- Source registry: one official university-hospital definition.
- Official source catalogue: one matching catalogue entry.
- Public listing status: 'not_verified'.
- Enabled: false.
- Adapter: none.
- Runtime configured: no.
- Target inventory: one source-catalogued institution row, with URL status 'not_verified'.
- Production scan: none.

## Duplicate and conflict checks

- Base main SHA: 1a61032620f206f9c591a973275cb4890311a154.
- No beun_hospital_purchase key existed in the main registry or source catalogue.
- No beun_hospital target ID existed in the target inventory.
- Branch search for 'beun' returned no existing branch.
- Repository open-PR search returned no open PR; PR search for 'BEUN' returned no prior matching PR.
- No Medicana work was repeated: its supplier-registration-only lead was already handled in prior PRs and remains target-only because it is not a public tender feed.

## KPI delta on this PR branch

| KPI | Main baseline | PR branch | Delta |
|---|---:|---:|---:|
| Registry definitions | 118 | 119 | +1 |
| Official source catalogue | 81 | 82 | +1 |
| Aggregator catalogue | 2 | 2 | 0 |
| Public-access verified registry sources | 64 | 64 | 0 |
| Adapters implemented | 7 | 7 | 0 |
| Runtime configured sources | 7 | 7 | 0 |
| Target inventory institutions | 100 | 101 | +1 |
| Source-catalogued targets | 63 | 64 | +1 |
| Target-only institutions | 37 | 37 | 0 |
| Gazi independent recall sample | 0/8 capture; 0/8 end-to-end; 8 false negatives | unchanged | 0 |
| Dedup benchmark | not measured | not measured | 0 |

The target row is an institution target, not an additional adapter or production source. The new endpoint is not counted as public-access verified.

## Next verification

1. Obtain a read-only request to the official e-purchasing destination from an environment that can reach it.
2. Confirm whether a public notice list exists, whether authentication is required, and whether records expose stable dates, detail links and attachments.
3. Test pagination and repeat retrieval before considering an adapter.
4. If the destination is only an authenticated supplier portal or a non-public workflow, keep the source disabled and unverified.
