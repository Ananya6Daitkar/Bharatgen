# SameMark evaluation report — 17 December 2026

## Evaluation status

**No independent multilingual accuracy claim is currently supported.** This report separates the existing live Param 2 smoke run, a new live Version Mesh workflow check, and deterministic offline tests. None of these fixtures are human-reviewed exam truth.

## Existing live Param 2 smoke test

The committed run has **16 controlled observations built from four developer-authored English–Hindi base questions**, with four layouts per base: original, stale-key shuffle, correctly re-keyed shuffle, and distractor-only shuffle. These cases are correlated and labels were constructed from the fixture. They are a request-pipeline smoke test, not a representative benchmark.

| Measure | Observed | Interpretation |
|---|---:|---|
| Exact assignment | 16/16 (100%) | Exact on this small constructed fixture only. |
| Position-only mapping baseline | 4/16 (25%) | Computed on the same constructed layouts; not an independent system or held-out baseline. |
| Constructed key-conflict labels | TP 4, FP 0, FN 0, TN 12 | Each positive is an injected stale-key layout; no real exam issue labels. |
| Conflict precision / recall / F1 | 1.00 / 1.00 / 1.00 | Arithmetic on four constructed positive cases and 12 controls; highly uncertain outside this fixture. |
| Human-review / unresolved status | 11/16 in the initial run | The model match did not remove need for human review. |
| Language coverage | English–Hindi only | No model performance has been measured for another language pair. |

The uncached rerun sends 34 distinct option/stem texts freshly to Param 2 and reuses those vectors for later permutations. Reproducible raw calls, cases, and metrics are in [`evaluation/live-results/2026-12-17`](evaluation/live-results/2026-12-17) and [`evaluation/live-results/2026-12-17-uncached-rerun`](evaluation/live-results/2026-12-17-uncached-rerun). The exact mapping result does not evaluate semantic translation errors because all expected pairs originate from authored base fixtures.

A fresh connected run at 12:43 UTC on 17 December 2026 again completed all 16 cases on the :8776 app: 16/16 exact constructed mappings, 4/4 injected conflicts, and 0/12 constructed control false positives. Across 160 case-text instances, 34 distinct texts were sent in fresh calls and 126 instances used cached vectors. The observed review-status counts were 8 needs bilingual review and 3 unresolved wording (plus two possible scoring-conflict and one layout-difference flags). Full raw outputs and generated metrics are in [`evaluation/live-results/2026-12-17-connected-rerun`](evaluation/live-results/2026-12-17-connected-rerun). This repeated smoke run is still not independent accuracy evidence.

## New Version Mesh verification

The local suite now has **35 passing offline tests**, including four mesh tests. The mesh tests use synthetic vectors and deterministic scenarios:

| Check | Result | What it verifies / does not verify |
|---|---:|---|
| Three shuffled versions with shared option identities | Pass | Pair assignments compose and the supplied keys map to one anchor position. Uses idealized basis vectors. |
| Manually specified inconsistent triangle | Pass | The cycle witness reports the conflicting option positions and retains “review” severity; it does not attribute fault. |
| Full mesh on seeded arbitrary/noisy vectors | Pass | Non-transitive pairwise assignments create a review state. This is algorithm stress, not Param 2 output. |
| Invalid version count / duplicate language / bad vector count | Pass | Input validation catches malformed requests before analysis. |

### Live Param 2 Version Mesh smoke check

On 17 December 2026, the connected local app processed one synthetic English–Hindi–Bengali item using the real Param 2 embeddings endpoint. It returned three pairwise mappings, found no top-assignment cycle conflict, and marked one Hindi–Bengali edge ambiguous because an alternate mapping fell within the provisional margin. Status: **Review required**. The call embedded 3 newly worded stems and reused 12 previously cached option vectors (15 texts total); therefore, this was a real API-path check, not 15 fresh embeddings. No answer keys were supplied. Raw API output is in [`version-mesh-live.json`](evaluation/live-results/2026-12-17/version-mesh-live.json).

This single synthetic check confirms that the connected API, mesh route, pair analysis, ambiguity flag and response shape work together. It does not measure translation quality, multilingual accuracy, cycle-detection sensitivity or real-exam performance.

To reproduce the UI flow when the updated server is running and the key is connected:

1. Open **Version Mesh**.
2. Click **Load synthetic 3-language example**.
3. Click **Run version mesh with Param 2**.
4. Inspect the three pairwise matrices, proposed mappings, stem/option evidence, key-lineage result and cycle report.
5. Download the audit JSON. The synthetic example validates workflow and should not be counted as exam accuracy. The recorded API response is one smoke check; running the UI again may reuse cached vectors.

## Dataset audit and gaps

- **16 live cases:** four authored English–Hindi base items × four deterministic transformations; correlated, constructed labels, no human adjudication.
- **20-item English–Hindi preview:** licensed CC BY BharatGen BhashaBench-Multi sample; the dataset card discloses automated translation and upstream model-based evaluation. It has no blind-review labels yet. It is a secondary pilot only, not gold exam translation truth.
- **Historical court examples:** useful to explain consequences but not automatically redistributable and not suitable as benchmark labels unless exact text, versions, rights, and adjudicated mappings are established.
- **Requested 300 multilingual base items:** not available. Do not fill this gap with repeated permutations or Param 2's own output.
- **New graph tests:** synthetic vectors only; no natural-language model outputs or translation labels.

## Benchmark design to execute

### Data and labels

1. Start with one small, rights-cleared pilot of at least 30 distinct *base items* across at least three language editions. Keep source ID, source version, language, subject, rights basis and cryptographic hashes. If only synthetic parallel items can be used, label them synthetic and do not generalize to exams.
2. Include clean translations, option reorders, wrong-option substitutions, duplicate/no-counterpart controls, meaning-changing qualifiers/negation, numerical/unit changes, ambiguous technical terms, changed stems, and difficult near-matches. Keep both positive and negative controls.
3. Two bilingual subject-appropriate reviewers independently label stem intent, option mapping, ambiguity, change type and confidence while blind to model output and keys. Preserve each initial label and adjudicate disagreements with reasons.
4. Freeze splits by source/base item before threshold selection. Keep every permutation/revision derived from a base in the same split. Keep a final held-out set untouched until the method is frozen.
5. Obtain organizer confirmation before using any inherited dataset with upstream AI translation/evaluation in a hackathon accuracy claim. Do not publish restricted exam content.

### Baselines and metrics

Run all systems on the same frozen items:

- **Position-only:** preserves A↔A, B↔B, C↔C.
- **Keyword-only:** declared normalized token overlap plus exact deterministic numeric/unit/negation cues; report the exact implementation. It is a baseline, not an AI model.
- **Param 2-only:** pairwise cosine matrix and maximum-weight one-to-one assignment, without the deterministic flags.
- **Param 2 + deterministic:** same mappings plus declared checks; any policy combining them must be frozen before test evaluation.
- **Version Mesh:** pairwise Param 2 assignments plus top-assignment cycle consistency; report both edge-level exact mappings and cycle-localization outcomes.

Report raw TP/FP/FN/TN, precision, recall, F1, exact mapping accuracy, stem-equivalence accuracy, false-positive rate, abstention/uncertainty coverage, key-lineage mismatches, cycle precision/recall, per-language-pair/domain counts, reviewer agreement, p50/p95 latency and API failure rate. Use confidence intervals appropriate to the sample and group uncertainty by base item, not by correlated permutation. Do not claim a release “pass” from aggregate accuracy alone.

## Reproducibility

```sh
python3 -m unittest discover -s tests -v
python3 evaluation/live.py
python3 evaluation/metrics.py evaluation/run-*/cases.jsonl
```

The first command is offline and uses synthetic logic/vector tests. The live runner defaults to port 8775; set `SAMEMARK_BASE_URL` for a different connected local preview. It runs the existing 16-case smoke fixture. The metrics command calculates results from a completed run. There is not yet a `Version Mesh` accuracy benchmark script because no independently labeled multilingual mesh dataset exists; the new algorithm is covered by `tests/test_mesh.py` and the one smoke output recorded above.

## Result statement for submission

“We ran the live 16-observation Param 2 pipeline smoke test twice on four developer-authored English–Hindi base items repeated under controlled option/key layouts: the fresh run returned 16/16 constructed mappings, 4/4 injected key conflicts, and 0 false positives among 12 controls. A separate live synthetic three-language Version Mesh smoke check made a real Param 2 request, produced three pairwise proposals, and surfaced one ambiguous edge for review. These are workflow checks, not independent accuracy evidence. The suite has 35 passing offline engineering tests. We do not claim validated multilingual accuracy.”
