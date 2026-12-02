# Scheduled readiness audit

## Production collection schedules

- The deployment workflow installs a VPS cron for weekdays at **09:00 and 17:00 Europe/Istanbul**. Deployment #209 installed these entries while deploying exact main SHA `476fdb5985a0325d2cd43cca1301675605269f67`. The deployment's immediate live collection produced seven ledger rows (six success, one Bezmialem error). The first timer-triggered post-install cron execution has not yet been independently identified in the ledger.
- The GitHub `five-minute-collection.yml` workflow declares `*/5 * * * *`. The latest inspected run #167 was a **push** event, not a scheduled event, and failed after the live scan because Bezmialem returned a DNS error. A sustained five-minute scheduled cadence is not yet proven.
- The separate `scheduled-collection.yml` API workflow is manual-only so it cannot duplicate the VPS 09:00/17:00 collection. Manual dispatch requires `GOZ_IHALE_API_URL` and `GOZ_IHALE_API_TOKEN`; missing secrets fail the job instead of returning a misleading green success. On 2026-12-02, its scheduled run #6 had reported success while logging that both secrets were absent and no API request was made. That run was not a collection success.
- GitHub `source-readiness.yml` runs a catalogue/readiness audit only. It prepares Python and prints source-catalogue state; it does not fetch websites, collect notices or write production scan-ledger rows.

## Evidence rules

- Count VPS scheduled collection only when a time-triggered scan-ledger run can be identified.
- Do not count push-triggered live scans, source-smoke CI or metadata-only readiness jobs as scheduled production collection.
- Distinguish a completed API health check from successful source scans; report each source status and failure reason separately.
