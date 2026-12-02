# VPS workflow serialization — 2026-12-02

## Why this is needed

PR #92 removed the redundant `push` trigger from the five-minute live-collection workflow. That fixed the observed push-triggered race between Five-minute live collection #170 and Deploy VPS #214.

A separate race remains possible: the five-minute schedule or a manually dispatched API collection can begin while a deployment is still rebuilding/restarting the VPS. The deployment workflow and five-minute workflow previously had different GitHub Actions concurrency groups, and the manual collection workflow had no concurrency group.

## Change

Use one repository-wide concurrency group, `gozihale-vps-operations`, for:
- Deploy VPS
- Five-minute live collection
- Manual Scheduled source collection

All three use `cancel-in-progress: false`. A scan is queued while a deployment or another collection owns the VPS operation group, instead of cancelling a deployment or running against a partially updated container.

The five-minute schedule remains `*/5 * * * *`; the manual workflow remains `workflow_dispatch` only; the VPS weekday 09:00/17:00 cron remains unchanged.

## Safety

- This PR changes workflow serialization only; it does not change the collector, source registry, runtime allowlist, adapters, database or notifications.
- The PR does not initiate a production scan.
- Merge only after CI validates the workflow files. After merge, observe one deployment and the next scheduled run to confirm the shared group serializes them.
