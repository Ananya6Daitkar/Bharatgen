# SameMark evaluation status

**Status: PENDING live API run.** No Param 2 outputs, measured accuracy or product-user results are currently included. A live request was attempted and returned HTTP 403 before any case completed. Diagnosis found Cloudflare returns error 1010 to Python’s default user-agent; an unauthenticated method probe with `SameMark/1.0` reached the endpoint. Updated code applies that app user-agent, verifies the credential on connection, and keeps TLS verification enabled. Restart and re-entry are needed before rerunning; no case result is claimed.

## Offline checks

`python3 -m unittest discover -s tests -v` completed **19/19 passing** on 17 December 2026. These tests use synthetic vectors and deterministic fixtures. `node --check web/app.js` and `node --check web/lab.js` also pass. These are engineering checks, not model-accuracy results.

## Live smoke benchmark design

`benchmark.py` builds 16 variants from four developer-authored English/Hindi option sets. Each base item appears in four layouts: original, stale-key shuffle, correctly rekeyed shuffle and distractor-only shuffle. The constructed labels include four scoring-conflict cases and twelve no-conflict controls. Variants share four base items, so they are not independent observations. The fixtures do not test translation quality and are not independently adjudicated examination questions.

The position-only baseline is derived from the fixture permutation by construction. It is not a measured model baseline. Exact mapping accuracy and scoring-conflict detection are separate metrics; a proposed discrepancy is not a verified scoring defect.

## Run and report

Start the local app with `python3 server.py`, enter the event key through **Model connection**, then run `python3 evaluation/live.py` from this directory. It writes one JSONL row per completed case and `report.json` under a timestamped `evaluation/run-*` folder. If a request fails, it writes `error.txt`; an incomplete run must not be summarized as 16-case accuracy. Run `python3 evaluation/metrics.py evaluation/run-*/cases.jsonl` to produce `metrics.json` from recorded rows.

Extend evaluation with independent bilingual reviewers, more base questions, Marathi and code-mixed data, and hard controls for negation, quantities, unit changes, duplicates, ambiguous synonyms, altered stems and invalid mappings before tuning thresholds. Split by base question before tuning. Report actual model ID, endpoint, latency and complete failures alongside scores. Do not infer population performance from this fixture.
