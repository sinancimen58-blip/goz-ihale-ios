# Configured source scan runner

The persistent VPS runner must execute every key in `GOZ_IHALE_ENABLED_SOURCE_KEYS` from the deployment's backend `.env`. The legacy six-source list is only a fallback for installations without that setting.

The source coverage audit and scan ledger remain distinct: configured does not mean fetched or successful. A source failure is recorded and does not stop the runner from attempting the remaining configured sources.

On 29 November 2026, deployment `e7b9287d2385671347102c39087812cb27216a96` configured seven reviewed sources, but `run_live_scan.py` still iterated a fixed six-key tuple. The deployment health audit therefore showed Sivas CÜBAP as configured while its scan status was `not_recorded`. This change makes the runner use the actual allowlist and adds a regression test for the seven-source configuration.

