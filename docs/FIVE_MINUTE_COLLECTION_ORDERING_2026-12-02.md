# Five-minute collection ordering — 2026-12-02

## Observed failure

On 2026-12-02, main commit `72424fa31e1470e0cdfb5320e983a110fdadde4e` triggered both:
- Five-minute live collection run #170
- VPS deployment run #214

Both workflows started at 09:03:45 UTC. The live-collection job reached the VPS before deployment #214 completed and ran the previous container. It reported Bezmialem as an error (0 fetched), so run #170 failed.

Deployment #214 then checked out the exact main SHA, rebuilt/restarted the service, ran live collection and verified public HTTPS health. Its production scan ledger showed 7/7 success, including Bezmialem with 117 fetched records.

This establishes a workflow-ordering race: the five-minute workflow had a `push` trigger on collector changes while the deploy workflow also runs on `push`, with no dependency between them.

Evidence:
- [Five-minute live collection #170](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46847216540)
- [VPS deployment #214](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46847216334)

## Change

Remove only the five-minute workflow's `push` trigger.

Retain:
- `*/5 * * * *` scheduled collection
- `workflow_dispatch` manual collection

The Deploy VPS workflow already performs the live scan after checking out the exact SHA, so a separate push-triggered scan is redundant and can hit the previous container. This change does not disable the five-minute schedule, modify the VPS cron, alter adapters or change the runtime allowlist.

## Validation boundary

- No production scan is initiated by this PR.
- GitHub Actions validates the workflow on the PR.
- After merge, verify the next scheduled five-minute run and the VPS weekday 09:00/17:00 scan ledger independently.
