# SameMark V2 strategy and implementation — 17 December 2026

## Selected direction

**SameMark Version Mesh: key-blind multilingual version-integrity review.** Given three or more editions of the same four-choice item, Param 2 proposes each pairwise option mapping. Deterministic code checks whether mappings compose around language triangles. If answer keys are supplied, deterministic code maps each key through the same proposed assignments and reports whether they point to the same anchor option. A reviewer sees the matrices, alternatives, cycle witnesses, model-call counts, and limitations in a downloadable evidence record.

The primary user is an examination-authority assessment or translation QA team preparing multiple language editions. The beneficiary is a candidate who should not face different interpretation or key treatment because of the language edition. This tool does not decide the candidate's answer, the correct translation, a remedy, or exam fairness.

## Five fundamentally different product directions considered

Scores are estimated with the user's internal rubric. They are strategic estimates, not official scores or measured outcomes.

### Direction A — SameMark Version Mesh (selected; 70/100)

- **Positioning:** Cross-version integrity review for final exam editions, before publication and during correction.
- **Problem / users:** Pairwise translation checks can leave the complete language set internally inconsistent; assessment authorities and multilingual reviewers need a way to localize disagreement.
- **Mechanism / three USPs:** Param 2 pairwise semantic vectors; one-to-one assignment over all 24 permutations; deterministic triangle-cycle check plus conditional answer-key lineage.
- **Add / improve / remove:** Add 3–23 version analysis and cycle evidence; improve reviewer exports with graph context; remove any implication that graph consistency certifies fairness.
- **Param 2 / data:** Only Param 2 creates embeddings. Needs authorized triple-or-more parallel MCQ versions with human mappings, including deliberate version-specific faults and clean controls.
- **Feasibility / competitor:** Medium-high in the existing Python/browser product; adjacent to item-bank, translation QA, and psychometric tools, which do not make SameMark novel by themselves. No global uniqueness claim.
- **Impact / demo:** Show clean three-language reorder, then an authorized or explicitly synthetic altered version that creates a cycle mismatch and a key-lineage difference. Measurable target: reviewer-confirmed issue localization precision, recall and review time.
- **Largest weakness:** A cycle can be caused by one bad translation, a model error, ambiguity, or bad source alignment. Without labels, the judge may see a clever graph but no proven useful detection.

### Direction B — Secure Exam Release Gate (65/100)

- **Positioning:** Pre-publication QA checklist that blocks final release until every item has a human disposition.
- **Problem / users:** Exam teams hand off items through translation, layout, keying, and approval, leaving late changes unverified; assessment operations teams are the users.
- **Mechanism / three USPs:** stable item/option IDs, deterministic version diff, and a reviewer-completion gate with signed evidence hashes.
- **Add / improve / remove:** Add lineage and role-based sign-off; improve current CSV paper workflow; remove standalone remedy simulation from the central path.
- **Param 2 / data:** Param 2 detects cross-language semantic candidates; authorized internal question versions required. Deterministic change tracking does most workflow logic.
- **Feasibility / competitor:** Product value is high but deployment needs identity, confidentiality, access control and integration; Pearson/TAO already offer authoring/version workflows.
- **Impact / demo:** Show an edit after translation approval invalidating sign-off; measure missed post-review edits and audit completeness.
- **Largest weakness:** Security/integration exceeds current hackathon scope; completion is not content correctness.

### Direction C — Evidence-backed Objection Triage (62/100)

- **Positioning:** Help exam reviewers investigate a candidate's specific challenge after a provisional answer key is released.
- **Problem / users:** Candidates must identify and substantiate a question-specific objection within a limited window; candidates and subject experts are users.
- **Mechanism / three USPs:** Multilingual retrieval of the same item across versions, official notice/corrigendum provenance, and structured evidence packet with no auto-written legal claim.
- **Add / improve / remove:** Add a consented intake and source registry; improve audit exports; remove broad public complaint feeds unless privacy and misinformation protections exist.
- **Param 2 / data:** Param 2 retrieves semantically matching question versions/notices; deterministic sources/citations and human verification required.
- **Feasibility / competitor:** Moderate technically, high governance/legal burden. Existing challenge portals and document search already cover parts.
- **Impact / demo:** Resolve a sourced question/version/corrigendum thread; measure time to assemble a complete evidence packet.
- **Largest weakness:** SameMark would not decide or file objections; sensitive candidate documents and exam content create serious privacy risks.

### Direction D — Multilingual Psychometric Drift Lab (58/100)

- **Positioning:** Research console for determining whether translated items behave differently for comparable candidates.
- **Problem / users:** Semantic review alone cannot establish equal difficulty; psychometricians and research institutions need response data and DIF analyses.
- **Mechanism / three USPs:** Param 2 semantic grouping; conventional DIF/logistic/Mantel–Haenszel statistics; expert review of language and construct explanations.
- **Add / improve / remove:** Add secure anonymized response ingestion and uncertainty intervals; improve issue tags; remove model-only difficulty labels.
- **Param 2 / data:** Param 2 can group candidate translations; actual response data and sample-size/power planning are essential; statistics are deterministic, no other AI.
- **Feasibility / competitor:** Low in the remaining build period and overlaps established psychometric packages/research methods.
- **Impact / demo:** Report language-specific item behavior after administration; measure DIF discoveries validated by experts.
- **Largest weakness:** No authorized response data; equal cosine is not equal difficulty; risk of confusing association with language-caused bias.

### Direction E — Blind Reviewer Reconciliation Workbench (67/100)

- **Positioning:** A secure double-review workflow for reconciling source/target item versions before an exam.
- **Problem / users:** Human reviewers can disagree about subtle changes, and review procedures vary; translators, SMEs, and QA leads are users.
- **Mechanism / three USPs:** blind independent labels, disagreement-preserving merge/adjudication, and Param 2-ranked evidence snippets/option matches.
- **Add / improve / remove:** Add reviewer assignment, audit, adjudication state; improve existing JSON merge/checkpoint flow; remove any feature that auto-collapses disagreement into a gold label.
- **Param 2 / data:** Param 2 prioritizes semantic candidates; primary labels remain human. Requires real reviewer access and rights-cleared content.
- **Feasibility / competitor:** High technical feasibility, but generic translation QA products already offer reviewer tasks and quality categories.
- **Impact / demo:** Show disagreement surfaced instead of hidden; measure inter-reviewer agreement, resolution time, and pre-release issues confirmed.
- **Largest weakness:** Workflow software alone is not differentiated, and true review requires people.

## Three breakthrough USPs for the selected direction

### 1. Language-cycle inconsistency witness

For the same four-choice item, an option correspondence should compose: if option A in version 1 maps to C in version 2 and C maps to B in version 3, the direct version-1-to-3 edge should map A to B. SameMark identifies positions where the pairwise top assignments disagree and displays the three edges and their evidence. This is a structural contradiction witness, not a verdict about which version is wrong. Competitors could reproduce it; its defensibility would come from safe integration, reviewed cases, stable item lineage, and measured review efficiency.

### 2. Key-blind semantics, then conditional key lineage

The model receives stems and options only. The answer keys are processed afterward by deterministic code. This separation asks two different questions explicitly: “which options appear to correspond?” and “do the supplied keys point to the same proposed option identity?” That reduces answer-key leakage into the semantic mapping and turns an abstract match into an actionable, conditional scoring review.

### 3. Uncertainty-preserving audit instead of a green stamp

Every pair exposes its best and near-best mappings, weakest linked option, score gap, stem cosine, cycle witnesses, and key assumption. The audit preserves unresolved cases and exports them rather than presenting a single “fair” score. This is a meaningful workflow capability, but not a patent or an exclusive claim.

## Feature addition / subtraction / transformation matrix

| Feature | Action | V2 treatment |
|---|---|---|
| Pairwise English/Hindi form | KEEP | Keep as a focused two-version analysis; describe it as one edge in a larger version set. |
| Param 2 API integration | KEEP / IMPROVE | Same fixed event endpoint and model; no other model/API. Embed every version's choices and stem once, then cache genuine vectors. |
| 24-permutation assignment | KEEP | Reuse for each pair; expose all near-best assignments and the uncalibrated gap/floor. |
| Parity Evidence Card | KEEP / IMPROVE | Show only after the mapping is explicitly described as proposed; calculate conditional key identity across all editions. |
| Cycle consistency | ADD | Compute all language triples from pairwise top mappings; show direct and composed paths. |
| Duplicate/negation/number/unit checks | IMPROVE | Label as limited deterministic cues; add only with tests and per-language declared coverage. |
| CSV paper audit | KEEP | A sequential review-completeness report, never a certification. Consider mesh batch import after independent pilot. |
| Reviewer decisions / revision history | KEEP / IMPROVE | Add stable option IDs and version lineage before relying on positional comparisons after edits. |
| Remedy simulator | DEMOTE / KEEP | Advanced, conditional education only; don't lead the product demo with suggested remedies. |
| Stem-option cosine “leakage” | DEMOTE or REMOVE | Keep informational only if judges understand that topical similarity does not prove leakage; remove if not. |
| Public grievance intake / complaint clustering | REMOVE FROM V2 | No consented dataset, privacy model, or verified complaint labels. |
| Candidate rank/population simulator | REMOVE FROM V2 | No authorized response records or validated assessment model. |
| OCR, PDF ingestion, auto-translation | DO NOT ADD | Would introduce security and unauthorized-model issues and expand scope without evidence. |

## Before / after

| | Previous SameMark | SameMark V2 Version Mesh |
|---|---|---|
| Primary task | Compare one pair and replay a pair of keys. | Find disagreements across a set of 3–23 language editions, then optionally inspect key lineage. |
| Model | Param 2 option/stem embeddings. | Same Param 2, each edition embedded once; no external AI. |
| Matching | One-to-one option assignment for one pair. | Same assignment on every pair plus deterministic triangle-cycle consistency. |
| Uncertainty | Alternative assignments and review flags. | Pair alternatives plus graph-cycle witnesses and provisional edge cues. |
| Human role | Confirm one pair. | Review the exact inconsistent edge(s), resolve or abstain; system does not choose a guilty version. |
| Evidence | Local run history and JSON/CSV export. | Version Mesh downloadable JSON with matrices, mappings, cycle paths, key assumptions, model counts, and limitations. |
| Validation | 16 correlated English/Hindi smoke variants from four authored bases. | Same prior smoke evidence; 35 offline tests verify deterministic logic; one live synthetic English/Hindi/Bengali API smoke check surfaced one ambiguous edge. No independent validation. |

## Technical architecture

```mermaid
flowchart LR
  UI[Version Mesh: 3–23 editions] --> API[Local Python API]
  API --> P2[BharatGen Param 2 embeddings only]
  P2 --> V[One cached vector per option and stem]
  V --> A[Cosine matrices + 24-permutation assignment per language pair]
  A --> G[Deterministic triangle-cycle consistency]
  G --> K[Optional key positions replayed after mapping]
  K --> H[Human review, uncertainty, downloadable audit JSON]
```

Each version sends four options and one stem. With *L* versions, the analysis uses *5L* texts and computes *L(L−1)/2* pairwise assignments. At the maximum 23 versions, that is 115 texts and 253 pairwise matrices (each assignment checks 24 permutations of four options). This is small deterministic combinatorics; request size, API quota, and latency still need live verification. Answer-key positions are not included in API text. The mesh UI states only stems/options go to Param 2.

## Memorable demonstration

1. Start with the reported NEET translation dispute and carefully distinguish the interim order/allegation from a final factual finding.
2. Open **Version Mesh** and load the clearly synthetic English/Hindi/Bengali reorder example.
3. Connect Param 2 and run. Show the three pairwise mappings, how they compose, and the conditional canonical key position. State that this clean example checks the mechanism, not translation accuracy.
4. Change one synthetic edition's distractor to a duplicated option or altered technical term. Rerun; show the exact pair/cycle evidence if it appears. If the embeddings do not flag it, count that as a demo failure and explain the limitation; do not force a desired result.
5. Download the audit. Explain that a trained reviewer decides which version, if any, is wrong and that no remedy is recommended.
6. Close with the existing 16-case smoke-test results and say plainly that there is no independent Version Mesh performance result yet.

## Internal tournament assessment

| Direction | Estimated score /100 | Tournament reason |
|---|---:|---|
| A. Version Mesh (selected) | **70** | Best novel mechanism/feasibility balance and strong visualizable evidence; not validated. |
| B. Secure Release Gate | 65 | High authority value, but needs integrations, roles and confidentiality controls. |
| C. Objection Triage | 62 | Direct student pathway, but privacy and misinformation risk; not a judge/court substitute. |
| D. Psychometric Drift Lab | 58 | Scientifically deep, but impossible to substantiate without authorized cohort data. |
| E. Blind Reconciliation Workbench | 67 | Strong process, but overlaps existing translation-management workflows and depends on human reviewers. |

Simulated judge perspectives and the detailed baseline score are in [the product audit](SAMEMARK_PRODUCT_AUDIT.md). The V2 estimated score stays low on independent evaluation until labels and a live mesh run exist. It is an honest planning aid, not a prize prediction.

## Remaining product limitations

- The mesh's cycle check uses each pair's top mapping. Near-best alternatives are listed but are **not** propagated through graph cycles yet.
- Pairwise top assignments can be wrong even when the graph is internally consistent.
- The model's similarity thresholds (`0.55`, `0.03`) are still provisional, not calibrated for this task or each language pair.
- The built-in three-language example is synthetic; it is not used as test accuracy evidence.
- Human and psychometric validation, secure multi-user workflow, rights-cleared primary data, and production deployment remain outstanding.
- The working feature is on `codex/samemark-v2`; the local process that already holds the event key has not been restarted, so its running API process does not yet expose `/api/mesh`. Restarting clears the in-memory key; reconnect through the local Model connection screen before a live mesh test.
