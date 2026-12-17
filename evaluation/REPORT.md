# SameMark evaluation status

## SameMarkBench status

The requested 300 validated multilingual **base** items have not been assembled. No new test labels or language-wise benchmark scores are claimed. The available event key/run is not sufficient to create independent gold labels, and this environment could not download source datasets or official question-paper files. See [SameMarkBench plan](SAMEMARKBENCH_PLAN.md) for provenance, labels, split and metric requirements. Existing 16-case live smoke data remains separate and unchanged.

**Live API smoke run completed 17 December 2026.** The verified event API returned embeddings for all 16 controlled variants using `param2-embedding`. Raw case outcomes and derived metrics are in [live-results/2026-12-17](live-results/2026-12-17/README.md).

## Measured live results

- Exact mapping: **16/16 (100%)**.
- Position-only baseline: **4/16 (25%)**, derived from the constructed permutations.
- Controlled conflict detection: **4 true positives, 0 false positives, 0 false negatives, 12 true negatives**.
- Mapping failures: **none**.
- Review states: 2 no-conflict, 2 possible conflict, 1 layout difference, 8 needs bilingual review, 3 unresolved wording.

All 16 model mappings matched the fixture gold. This is a single live run on four developer-authored English/Hindi base sets repeated across four layouts. The fixtures and labels are not independently adjudicated, and the variants are not independent. These scores are a pipeline smoke test only; do not present them as validated multilingual accuracy, broad generalization or proof of translation equivalence. The 8 mandatory-review states and 3 unresolved-wording states illustrate that exact mapping does not remove the need for reviewers. Similarity thresholds remain uncalibrated.

## Fresh uncached live rerun — 17 December 2026

After the connection check was corrected to bypass cached vectors, the current key was verified with a real request and the 16-case suite was rerun. All **16/16 mappings were exact**. The run sent 34 distinct option/stem texts to Param 2 as fresh inputs; 126 inputs across later variants reused those same valid vectors. To force fresh hashes without changing wording, the test added a trailing newline to each text. Raw outcomes and metrics are in [live-results/2026-12-17-uncached-rerun](live-results/2026-12-17-uncached-rerun/README.md).

On the constructed conflict labels, this rerun produced 4 true positives, 0 false positives, 0 false negatives and 12 true negatives (precision 1.00, recall 1.00 for this smoke set only). Review outcomes were 4 no-conflict, 2 possible scoring conflict, 2 layout difference and 8 needs bilingual review. These remain controlled pipeline checks on the same four developer-authored English/Hindi base sets, not independent validation or a basis for broader accuracy claims.

## Reproduce

Start the local app with `python3 server.py`, enter the event key through **Model connection**, and run `python3 evaluation/live.py`. The runner waits for verified API access, writes one JSONL row per completed case under a timestamped `evaluation/run-*` directory and prints each mapping outcome. Then run:

```sh
python3 evaluation/metrics.py evaluation/run-*/cases.jsonl
```

The committed `live-results/2026-12-17/` files are the actual run outputs, not generated test fixtures. Failed/incomplete runs should remain clearly labeled and must not be used as complete accuracy scores.

## Paper-level review workflow

Imported CSV questions can now be run sequentially through the same Param 2 analysis route. The app summarizes review states and credit changes, links to each item, exports a scoped JSON audit, and reports whether every question has a resolved reviewer decision and confirmed stems. This is a review-completeness signal only; it does not certify fairness or authorize publication. The 16-case results above predate this UI workflow and are unchanged.

## Parity Evidence Card

The review screen now presents the top mapping and all near-best alternatives with their conditional credit differences, best-to-next cosine score gap, and explicit key-blind/conditional scope. It prioritizes review when plausible mappings disagree about whether credit changes. The card uses the existing Param 2 result and deterministic replay; it makes no additional model calls and does not turn similarity into a fairness verdict. This is an interface and evidence presentation improvement, not new measured model performance.

## Benchmark design limits

`benchmark.py` builds 16 variants from four developer-authored English/Hindi option sets. Each base item appears in four layouts: original, stale-key shuffle, correctly rekeyed shuffle and distractor-only shuffle. The labels include four scoring-conflict cases and twelve no-conflict controls. This is not a representative examination sample. It does not test translation correctness, answer leakage detection accuracy or other languages. The position-only baseline is derived from the fixture permutation and is not an independent system.

Next evaluation work: build a small set independently reviewed by bilingual subject experts; include Marathi, code-mixed, negation, quantity/unit, duplicate, ambiguous-synonym, altered-stem and invalid-mapping controls; split by base question before threshold tuning; report latency and any abstention/error cases.
