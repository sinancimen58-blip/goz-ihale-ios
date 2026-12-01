# Source discovery — 1 December 2026: SBÜ Van Eğitim ve Araştırma Hastanesi

## Candidate endpoint

- Institution: SBÜ Van Eğitim ve Araştırma Hastanesi (distinct from Van Yüzüncü Yıl University Hospitals).
- Official listing: https://vaneah.saglik.gov.tr/TR-1353669/dogrudan-temin.html
- Verification date: 1 December 2026.
- Status: **catalog candidate only**. The official page opened and exposed a dated list on 9 November 2026. The visible entries include biomedical durable-device calibration/metrology services, an RVG sensor cover, and equipment service/purchases. No ophthalmology-specific procurement item was verified in the visible current list.
- Repeatable extraction, pagination/feed behavior, attachment retrieval, terms, adapter fit, and production scan are not validated.

## Proposed metadata (not applied in this PR)

- Suggested source key: `van_sbu_eah_purchase`
- Suggested source group: `public_hospital`
- Official: yes
- Public listing: verified at page level, but notice-feed extraction remains unverified
- Adapter: none
- Enabled/configured: no
- Production scan: none

## Duplicate/conflict check

- Main source catalogue and runner registry do not contain a SBÜ Van EAH-specific key.
- The institution target inventory includes Van Yüzüncü Yıl University Hospitals; this candidate is a distinct SBÜ Van Eğitim ve Araştırma Hospital, not a duplicate institution.
- Existing open PRs #63 and #64 change `backend/app/collector/source_catalog.py` and its tests. This PR intentionally changes only this evidence document, avoiding those shared files and PR #65's evidence filenames.
- The metadata record is deferred until the pending catalogue reconciliation PRs merge, to avoid overlapping source-catalog edits.

## Evidence

- Official listing: https://vaneah.saglik.gov.tr/TR-1353669/dogrudan-temin.html
- The listing identifies the hospital as SBÜ Van Eğitim ve Araştırma Hastanesi and displays dated purchase/service notices; current visible page content includes medical-device maintenance/calibration and sensor-related procurement.

No adapter, runtime configuration, target inventory entry, or production scan is added or claimed.
