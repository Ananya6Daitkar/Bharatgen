# SameMark product audit — 17 December 2026

## Verdict

SameMark addresses a real, documented problem, but the previous implementation is a capable **bilingual option-alignment prototype**, not yet a proven examination-fairness product. Its strongest path is a bounded pre-publication integrity review: find conflicting cross-language option relationships and answer-key lineage across all available editions, then send the exact evidence to a qualified reviewer. It must not claim that embeddings prove equivalent difficulty, translation correctness, or unfairness.

The redesigned working branch adds a **Version Mesh** workflow. It accepts 3–23 four-option language editions, obtains embeddings only from BharatGen Param 2, computes each pair's one-to-one option assignment, checks mapping cycles, optionally compares key positions through the proposed canonical mapping, and exports the evidence. A cycle mismatch says the pairwise proposals disagree; it does not say which language is wrong. Near-best mappings and weak edges remain review signals.

## Verified event criteria and fit

The official Embeddathon page describes four qualitative criteria: usefulness for people in India, end-to-end operation, result quality, and clarity. It publishes no numeric weights. It requires Param 2 Embedding to be the product's only AI model, every model call to be disclosed in the README, and the public GitHub repository to include a short evaluation. A live demo is optional. [Official event rules and criteria](https://bharatgen.com/events/embeddathon/), [submission checklist](https://bharatgen.com/events/embeddathon/submissions/).

| Official criterion | Previous product | Version Mesh build | Remaining evidence gap |
|---|---|---|---|
| Useful for India | Addresses documented translation/key problems; users and consequences are plausible. | Expands the unit of review from two editions to the full supplied language set. | No examiner deployment, student outcome study, or prevalence estimate. |
| End to end | One item or CSV paper: Param 2 proposal → human review → conditional scoring/export. | Adds a runnable 3–23 edition graph and downloadable audit. | Local prototype only; no secure exam-system integration or production deployment. |
| Result quality | Actual 16/16 exact mapping in a deliberately small smoke fixture; no independent labels. | 35 deterministic offline tests plus one live synthetic three-language Param 2 smoke check. | No independent multilingual accuracy measurement. |
| Clear explanation | Results exposed useful evidence but opened on a form that assumed prior context. | Existing judge-first case story plus an explicit mesh explanation and limits. | Usability still needs a cold-user walkthrough. |

## Baseline judging score

These numbers use the user's internal 100-point rubric; they are **not** official event scores or predictions. Current build self-assessment: **60/100, uncertainty ±8**.

| Criterion | Score | Reason |
|---|---:|---|
| Originality and breakthrough potential | 10/20 | Important domain, but pairwise bilingual semantic alignment and replay are not by themselves a new category. |
| Param 2 technical integration | 13/20 | Real cross-language embedding use and key-blind matching; only one pair at a time, with provisional thresholds. |
| Real-world impact | 10/15 | Court and examination records show consequences; no evidence yet of reduced error rates or student outcomes. |
| Technical depth and reliability | 9/15 | Assignment, alternatives and deterministic checks; no representative multilingual labels, stable choice lineage, or production security. |
| Competitive differentiation | 5/10 | Clearer than generic translation; overlap with established translation QA and item-bank workflows. |
| Demonstration quality | 7/10 | Strong documented case replay and evidence card; the initial screen required a first-time judge to infer the workflow. |
| Feasibility | 4/5 | Local app works and model boundary is simple; API service is event-bound and no production host is set. |
| Evaluation quality | 2/5 | The 16 observations are four developer-authored English–Hindi bases repeated four ways. |
| **Total** | **60/100** | A useful prototype with a large evidence gap. |

## Five biggest weaknesses that could cost the prize

1. **The old unit of analysis was too narrow.** One English–Hindi pair cannot reveal a contradictory mapping across three or more published editions. Version Mesh now reports pairwise ambiguity and cycle consistency; its live synthetic smoke check is not validation evidence.
2. **The headline metrics are easy to overread.** The 16/16 exact mapping and 4/4 conflict findings come from four authored base items and constructed permutations; 11/16 runs still required review or had unresolved wording. They are pipeline smoke evidence only.
3. **Cosine similarity cannot reason about every critical change.** Negation scope, mathematical relations, units, technical terms, ambiguity and construct drift require deterministic checks and expert judgment. Selected regex flags do not cover every Indian language.
4. **No independent result-quality evidence.** There are no two-reviewer, adjudicated labels for the candidate batch, no rights-cleared primary paired corpus, and no representative per-language sample. The 20-item BharatGen batch is upstream machine translated and remains a secondary pilot candidate.
5. **The authority and student outcome loop is incomplete.** SameMark is a local reviewer aid, not an exam-authority release gate, grievance portal, candidate remedy tool, or validated psychometric system. A conditional mark scenario is not an approved remedy or a count of affected students.

## Feature audit

| Existing or proposed feature | Decision | Rationale / change |
|---|---|---|
| Param 2 option embeddings | KEEP | Relevant use of the permitted model for cross-language semantic candidate retrieval. Keep keys and reviewer decisions out of model inputs. |
| 24-permutation one-to-one assignment | KEEP | Better than four independent nearest-neighbour choices because it prevents reusing a target option. Make its uncertainty visible. |
| Parity Evidence Card / conditional key replay | KEEP, CLARIFY | Useful only after a reviewer accepts the mapping. Label all marks as conditional. |
| Version history / regression view | IMPROVE | Current position-based comparisons can confuse reorder with edit. Next work should persist stable choice IDs and explicit version lineage. |
| CSV paper audit / completeness | KEEP, RENAME IN COPY | A review-completeness measure is useful; never call it a fairness, readiness, or publication certification. |
| Negation, units, quantity, overlap flags | IMPROVE | Publish supported language/token coverage; expand deterministic numeral and unit normalization only with tests. Flags are not semantic findings. |
| Single-pair form as the only start | REPLACE AS PRIMARY STORY | Retain it as the detailed analysis workspace; make multi-version graph the novel product demonstration. |
| Remedy simulator | DEMOTE TO ADVANCED / KEEP | Demonstrates policy sensitivity, but risks implying legal advice or an endorsed remedy. Keep assumptions explicit and away from the primary release decision. |
| Answer-leakage semantic cue | DEMOTE / REFRAME | Cosine-to-stem is not leakage detection. Keep only as informational evidence or remove if judges read it as a verdict. |
| “All student language issues solved” / “fairness certified” | REMOVE FROM CLAIMS | Unsupported by task scope, data, and evaluation. |
| N-way option identity cycle audit | ADD (implemented on branch) | New technical mechanism over pairwise proposals; routes contradictory edges to review and checks key lineage conditionally. |
| Independent two-reviewer evaluation | ADD AS GOVERNANCE, NOT AI | Existing flow supports blind reviews and adjudication; actual reviewer labels remain a human task. |

## Skeptical judge simulation after the redesign

Simulated perspectives, not actual independent judges. Every perspective asks for a live Param 2 run and independent labels before treating cycle flags as useful detection.

| Perspective | Simulated score /100 | Likely challenge |
|---|---:|---|
| BharatGen engineer | 72 | Is the API really Param 2 only? Do alternatives, language cycles, and key handling work with live embeddings and quotas? |
| IIT Bombay product judge | 70 | Does the graph solve a painful workflow better than a good bilingual reviewer with a spreadsheet? |
| Examination authority | 75 | Can this run securely before publication, preserve paper secrecy, and fit existing translation review? |
| Regional-language student | 64 | Does it change anything for a candidate, or does it only create an internal report after harm? |
| Assessment researcher | 62 | Cycle consistency is not construct equivalence or psychometric fairness. Where are the blinded labels and DIF data? |
| Skeptical competitor | 68 | The graph is straightforward to reproduce; what defensible data, workflow adoption or measured gains make it durable? |

Average simulated perspective: **68.5/100**. This is an internal challenge exercise, not a forecast. Main fatal risk: judges may see a mathematically neat graph with no evidence it improves reviewer decisions. The next proof is a blinded pilot with independently reviewed 3+ language editions and hard negatives.

## What this audit does not establish

The product is not a translation engine, examination authority, appeal filing service, candidate-level rank simulator, or fairness certification. Historical cases establish that disputes and consequences occur; they do not label the new Version Mesh cases or validate SameMark. See [breakthrough research](SAMEMARK_BREAKTHROUGH_RESEARCH.md), [V2 strategy](SAMEMARK_V2_STRATEGY.md), and [evaluation report](SAMEMARK_EVALUATION_REPORT.md).
