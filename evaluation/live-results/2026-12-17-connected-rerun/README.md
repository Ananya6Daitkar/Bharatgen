# Fresh connected Param 2 run — 17 December 2026

Executed at 12:43 UTC against the connected local preview `127.0.0.1:8776` using the repository's 16-case smoke fixture. The API returned a result for all 16 cases.

## Observed results

- Exact option mappings: **16/16** on four authored English–Hindi base items expanded into four correlated layouts each.
- Position-only mapping baseline: **4/16** on the same constructed cases.
- Constructed stale-key conflicts: **4/4** detected; false positives: **0/12** constructed controls.
- Model calls: 34 distinct texts embedded in fresh Param 2 requests across the run; 126 text instances reused from the connected server's cache. Each of 16 cases contains 10 input texts. No answer-key position was sent to the API.
- Review status counts: 2 `No conflict detected`, 2 `Possible scoring conflict`, 1 `Layout difference`, 8 `Needs bilingual review`, 3 `Unresolved wording`.

`cases.jsonl` records the case inputs/results and model-call metadata; `report.json` records exact mappings; `metrics.json` is calculated by `evaluation/metrics.py`. The labels are generated from the known constructed transformations, the variants are correlated, and the set is not independently adjudicated. These results demonstrate a live pipeline smoke test only; they are not representative exam accuracy or proof of semantic equivalence.
