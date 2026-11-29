# Live-source activation on the VPS

The collector is opt-in. The current deployment helper configures **six reviewed official HTML listing sources**: KHGM central notices, DMO, Pamukkale University Hospital, Türk Kızılay, Bezmialem Vakıf University and İstanbul Yeni Yüzyıl University. The scan runner iterates all six keys; a source-level error is logged and does not prevent later sources or outbox/summary checks from running, but the script returns a non-zero exit status if any source failed. It preserves unrelated .env entries, generates a write token if none exists, rebuilds Docker Compose and runs all six configured scans. The two foundation-university listings use conservative public-list extraction; protected documents are not fetched.

From the repository backend folder on the VPS:

```bash
bash scripts/enable_live_collection.sh
```

The script keeps the API bound to loopback by Docker Compose. It does not expose port 8000 or configure a reverse proxy. If cron is already active and the script is run as root, it installs an isolated `/etc/cron.d/gozihale-collection` schedule for weekdays at 09:00 and 17:00 Europe/Istanbul. It does not automatically skip Turkish public holidays. If cron is inactive, the initial scan still runs and no schedule is installed.

After the run, inspect:

- `/api/health`
- `/api/sources`
- `/api/scan-summary`
- `/api/collected-notices`
- `/api/priority-notices`

## Post-merge verification note — 29 Nov 2026

PR #3 merged as `e3449df874cf95b2f8af714a5eb6c0c78d3f261e`, adding Bezmialem and Yeni Yüzyıl to the deployment configuration. Production deployment of that commit and a successful scan-ledger record for each source must be checked separately. The previous confirmed production scan was the four-source run; it is not evidence for these two new sources. In the current check, GitHub commit-status retrieval returned no entries and public health retrieval failed through the available fetch proxy, so six-source production activation is **not verified** here.

The script does not configure iOS signing, push-notification credentials or user authentication. Do not expose the write token or the plain HTTP API to the internet.

Each scheduled live scan also checks the Telegram outbox. If server-side Telegram credentials are configured, it calls the protected `/api/dispatch-alerts` endpoint to attempt delivery of retained alerts and prints delivery counts. If credentials are absent, it skips dispatch and reports the retained pending count; no alert is discarded. The scheduled runner never prints token or chat-ID values.


## Deployment workflow verification semantics

The SSH deployment step may return non-zero when an individual source scan fails, even after the commit has been deployed and local API/storage/TLS checks succeed. The workflow now allows the public HTTPS verification step to run after that outcome and requires the public health endpoint to report the exact workflow commit SHA. A failed source scan is recorded as a warning in the summary; public health verification still fails the job if the deployed SHA or storage checks do not match.
