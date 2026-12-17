# Fresh Param 2 smoke rerun — 17 December 2026

This is a live API pipeline smoke test, not a validated multilingual accuracy study. The 16 controlled cases reuse four developer-authored English–Hindi base option sets across original, stale-key, rekeyed and distractor-only layouts. Labels are constructed from those permutations and are not independently adjudicated.

The runner used the configured BharatGen `param2-embedding` API through the local SameMark server. To force cache misses without changing the wording, it appended a trailing newline to each option and stem. This produced 34 newly embedded distinct inputs; subsequent controlled variants reused those genuine vectors (126 cached inputs across all case calls).

## Results

- Cases: 16; exact option mappings: **16/16**.
- Fresh Param 2 inputs: **34**; cached inputs reused: **126**.
- Constructed conflict check: TP 4, FP 0, FN 0, TN 12 (precision 1.00, recall 1.00 on this constructed set).
- Position-only baseline: 4/16 exact (25%).
- Review outcomes: 4 no-conflict, 2 possible scoring conflict, 2 layout difference, 8 needs bilingual review.
- Mapping failures: none.

The values above describe only this controlled smoke set. They do not establish generalization, translation quality, fairness, or performance on official examination papers or languages beyond English and Hindi. Similarity thresholds remain provisional.

`cases.jsonl` contains each expected mapping, actual mapping, review state and model-call cache metadata. `metrics.json` contains the calculations derived from those rows. No API key is stored here.
