# Gözİhale coverage KPIs and benchmark

## Scope and definitions
The inventory is the nationwide target: public procurement portals, agencies, universities and hospitals, municipalities, foundation universities, private hospital groups, independent eye centres, and discovery sources. **Catalog-only is backlog, not out-of-scope.** Each source progresses through discovery, public-access verification, adapter implementation/configuration, scan ledger evidence, and relevance review.

## Operational coverage
Run from the backend directory or repository root:
```bash
PYTHONPATH=backend python backend/scripts/coverage_kpi_report.py
PYTHONPATH=backend python backend/scripts/coverage_kpi_report.py --json
```
Counts are grouped by the registry's `source_group` taxonomy. They are inventory/local-ledger metrics; they do not by themselves prove production state. Runtime configuration, adapter implementation, and latest scan success are separate fields.

## Recall benchmark
The CSV at `backend/data/notice_recall_benchmark.csv` is an **empty template** until independent reviewers add real notices. Do not seed it with invented examples. Each row represents a manually reviewed notice candidate from an independently checked publisher page, archive, or official notice list:
- `reference_id`: stable ID or URL fragment identifying the item (avoid credentials or private data).
- `source_key`: registry source key.
- `manual_relevant`: ground-truth ophthalmology relevance label.
- `detected`: whether the collector extracted the candidate.
- `system_relevant`: whether it passed the end-to-end system relevance filter and was retained. Must be false when detected=false.
- `reviewed_at`, `notes`: audit context.

Metrics:
- **Capture recall** = manually relevant records extracted / manually relevant records reviewed.
- **End-to-end recall** = manually relevant records retained as relevant / manually relevant records reviewed.
- **Precision** = manually relevant retained / all records retained as relevant in the benchmark.
- False negatives must be recorded explicitly; empty benchmark means recall is unmeasured, not zero or 100%.

A benchmark row must be checked independently from Gözİhale's output. For misses, record `detected=false` and `system_relevant=false`; for candidates filtered out, `detected=true` and `system_relevant=false`. Do not count production recall from a test-only fixture.

## Duplicate consolidation
The report reads the current `notice_source_observations` table. `extra_observations` (observations minus distinct fingerprints) is a **current cross-source consolidation proxy**, not a historical duplicate rejection rate: repeat scans of the same source URL are upserted and rejected attempts are not separately logged. A true dedup reduction/false-merge KPI requires a separately adjudicated duplicate-pair benchmark and logging of duplicate decision outcomes.

## Failure reporting
Report per-source scan statuses and failure causes (DNS/connection, HTTP, timeout, parse/layout change, missing configuration, access not public, or not yet implemented). A successful empty scan is distinct from a failed scan. Do not label catalogue metadata or isolated CI smoke tests as production scan success.
