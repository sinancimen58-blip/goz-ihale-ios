# Live collection concurrency — 2026-12-02

## Observed overlap

After main commit `72424fa31e1470e0cdfb5320e983a110fdadde4e` was pushed, two workflows started from the same push:

- Deployment #214: https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46847216334
- Five-minute live collection #170: https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46847216540

The five-minute run connected to the VPS while deployment was still replacing the API container. It ran at 2026-12-02 09:03:50 UTC and recorded Bezmialem as an error (0 fetched). The deployment workflow was independently building/restarting the same service. This proves workflow overlap; it does not establish that duplicate notices were persisted.

The same push also ran main backend CI #690 and source smoke #217. Source smoke on the new code collected Bezmialem successfully after skipping the two DNS-broken navigation links, while the overlapping live run hit the old container. This is a deployment/collection race, not a remaining root-host DNS outage.

## Changes

- Remove the `push` trigger from the five-minute live-collection workflow. Main pushes are already handled by the deployment workflow; five-minute collection remains scheduled every five minutes and manually dispatchable.
- Give deployment and five-minute collection the same GitHub Actions concurrency group, `gozihale-live-scan`, with `cancel-in-progress: false`.
- Add a non-blocking POSIX file lock at `/tmp/gozihale-live-scan.lock` in `run_live_scan.py`. It is shared by deployment, five-minute Actions and the VPS weekday cron because all invoke the same script on the VPS.
- If a scan is already running, the second invocation exits successfully with an explicit `skipped` result and does not call the API.
- Add regression tests for lock exclusion/release, skip behavior and workflow concurrency.

## Scope and limitations

- The five-minute schedule remains configured; recent regular scheduled-event cadence still requires observation.
- The VPS weekday 09:00/17:00 cron remains configured. Turkish public-holiday exclusion is not yet implemented.
- This change serializes the existing collection entry points; it does not change source adapters, source allowlists, notice matching or deduplication logic.
- No duplicate-rate or recall percentage is inferred from this overlap.
