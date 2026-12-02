# Official source discovery — Bilecik, Sivas and Etimesgut (2026-12-02)

## Summary

This discovery pass adds two official public procurement listings as disabled, adapter-free sources and records one additional hospital as target-only. No adapter, runtime allowlist, production scan or notice-ingestion behavior is changed.

## 1. Bilecik Eğitim ve Araştırma Hastanesi — public listing verified

- Official listing: https://bilecikeah.saglik.gov.tr/TR,95568/dogrudan-temin.html
- Directly opened on 2026-12-02. The official page is dated 2026-11-30 and exposes dated direct-purchase records.
- The page links paired technical-specification and offer-letter PDFs. The visible sample includes entries dated 2026-11-23 and a two-item Foley catheter purchase dated 2026-11-30.
- This is a real public purchasing list, not merely a purchasing-unit information page. No ophthalmology-specific notice is claimed from this sample.
- Classification: registry + official source catalogue + target inventory; `public_access_status=verified`; disabled; `adapter_kind=none`.
- Pagination/feed continuity, full PDF extraction and repeatable retrieval have not been tested. No adapter or production scan is claimed.

## 2. Sivas İl Sağlık Müdürlüğü — public listing verified

- Official listing: https://sivasism.saglik.gov.tr/TR-1902/dogrudan-temin.html
- Directly opened on 2026-12-02. The official page is dated 2026-11-30 and presents a dated table of direct-purchase notices and document links.
- The visible list includes a 2026-12-03 deadline, mammography-device maintenance dated 2026-11-20, medical-consumables procurement dated 2026-09-23 and test/control/calibration for provincial health facilities dated 2026-10-06.
- The site navigation explicitly groups the endpoint under “İhaleler → Doğrudan Temin” and identifies the directorate and its affiliated health facilities.
- This is a distinct provincial-directorate source, not the existing Sivas State Hospital, Sivas Numune Hospital or Cumhuriyet University source.
- Classification: registry + official source catalogue + target inventory; `public_access_status=verified`; disabled; `adapter_kind=none`.
- Attachment extraction, full pagination and recurring-feed continuity have not been tested. No adapter or production scan is claimed.

## 3. Etimesgut Şehit Sait Ertürk Devlet Hastanesi — target-only

- Current purchasing-unit page: https://etimesgutdh.saglik.gov.tr/TR-1547373/satin-alma-birimi.html
- Historical purchase/tender information page: https://etimesgutdh.saglik.gov.tr/TR,197128/satin-alma--ihale-bilgileri.html
- The current purchasing-unit page was opened on 2026-12-02 and is dated 2026-07-01; it confirms that the hospital has a purchasing unit and describes its purchasing responsibilities.
- The older “Satın Alma / İhale Bilgileri” page is dated 2024-09-25. Its accessible table renders as empty rows, so it does not establish a current, repeatable public notice feed.
- Classification: target inventory only, `registry_status=target_only`, `url_status=purchase_unit_only`. No source-registry or source-catalogue entry is created. This institution is not counted as a discovered source.

## Duplicate and conflict checks

- Main was inspected at exact SHA `72424fa31e1470e0cdfb5320e983a110fdadde4e`.
- No existing registry key, official source-catalogue key or target ID was found for Bilecik EAH, Sivas İl Sağlık Müdürlüğü or Etimesgut Şehit Sait Ertürk Devlet Hastanesi.
- No open PR existed at branch creation time; no matching Bilecik, Sivas-İSM or Etimesgut discovery branch existed.
- Existing Sivas State Hospital and Sivas Cumhuriyet University records remain distinct and unchanged.
- No runtime source is enabled. No adapter is implemented.

## KPI delta if merged

| KPI | Before | Expected after merge |
|---|---:|---:|
| Registry records (source definitions) | 116 | 118 |
| Official source-catalogue entries | 81 | 83 |
| Aggregator catalogue entries | 2 | 2 |
| Public-access verified registry sources | 62 | 64 |
| Adapters implemented | 7 | 7 |
| Runtime configured sources | 7 | 7 |
| Target inventory institutions | 97 | 100 |
| Source-catalogued target institutions | 61 | 63 |
| Target-only institutions | 36 | 37 |
| Independent recall benchmark | unchanged | unchanged |
| Dedup benchmark | not measured | not measured |

The target-only Etimesgut institution increases target inventory only. It is not included in source counts. The two public listings increase registry and catalogue discovery counts, but do not increase adapters, runtime configuration or production scan success. Recall and dedup ratios are not inferred.

## Follow-up

1. Test Bilecik and Sivas İSM attachment handling and pagination with read-only probes.
2. Observe repeat retrieval on later dates before adapter work.
3. Implement an adapter only after stable listing behavior, link resolution and attachment semantics are confirmed.
