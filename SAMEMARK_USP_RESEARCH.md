# SameMark breakthrough USP research

**Prepared:** 17 December 2026  
**Scope:** Research and recommendations only. No product/frontend/backend changes are made by this report.  
**Decision context:** BharatGen Param 2 Embeddathon asks for an India-useful product, end-to-end function, result quality and clear explanation; Param 2 Embedding must be the product's only AI model. There is no official numeric 99+/100 rubric, and no research can promise first prize.

## Executive recommendation

SameMark’s current product and its strongest future USP are not “translation checking” in general. The more distinctive target is **silent assessment inequivalence**: two language forms may look like translations and use the same marked letter, while the item changes what a student must infer, the strength of distractors, a key qualifier, or the likely credit awarded. SameMark can put the answer key aside, propose one-to-one answer-choice correspondences with Param 2, expose competing mappings and deterministic warning evidence, then replay the scoring rule only after the correspondence is reviewed.

**Signature USP — Bilingual Assessment Parity Audit:** a pre-publication, item-by-item “same construct / same response meaning / same credit?” audit. It reports a transparent *Parity Evidence Card* per item: source and version identifiers; stem confirmation; best and alternative option mappings; keyword/cosine evidence; negation, quantity, unit and qualifier checks; answer-key-blind alignment assurance; conditional scoring counterexample; reviewer resolution; and an exportable audit trail. It explicitly separates three propositions: semantic alignment proposal, human-confirmed equivalence, and arithmetic consequence. It never calls an item unfair or approves publication.

The key synthesis is **semantic matching + adversarial minimal-pair checks + score replay + calibrated abstention + provenance/version history**. This combines useful ideas from winner projects (specific user need, visible alternatives, user agency), international assessment QA (independent verification, documented adaptations, field/statistical checks), SameMark’s current answer-key-blind assignment and review workflow, and court evidence that remedies can themselves create arbitrary outcomes. It remains a product hypothesis until the benchmark and editor pilot show value.

## Existing SameMark inspection

Inspected `samemark/README.md`, `engine.py`, `lab.py`, `server.py`, `web/index.html`, `web/app.js`, `evaluation/REPORT.md`, the committed live run, and `docs/competitive-inspiration.md`.

| Exists now | Evidence and limits |
|---|---|
| Param 2 alignment proposal | `engine.align` normalizes vectors, forms a 4×4 cosine matrix and searches all 24 bijections; it does not receive answer keys. Similarity/margin thresholds remain uncalibrated. |
| Scoring replay | Deterministic `replay()` compares credit under a proposed mapping and two keys. This is conditional on mapping being correct; it does not solve the question. |
| Human review | Stems require user confirmation; alternatives/review states are exposed; the paper CSV audit processes up to 200 imported items and records review completeness, which is not fairness certification. |
| Limited risk flags | Duplicate options, selected negation/qualifier terms, stem numeric differences, selected units, literal stem-option overlap and uncalibrated stem/option cosine indicators. Coverage is narrow; flags are not semantic fact checks. |
| Remedy scenarios | Four-option arithmetic for current keys, re-key, item exclusion and universal credit, conditional on a human-approved mapping. No candidate-level population or rank model. |
| Actual API result | 16/16 mapping on four authored English–Hindi item sets repeated as four layouts; 4/4 injected stale-key conflicts flagged and 0/12 false flags on constructed controls; 11/16 need review/unresolved. This is smoke evidence, not independent accuracy. |
| Not present | 300-item independently labeled multilingual benchmark; OCR/PDF ingestion; translations; full construct equivalence measurement; calibrated thresholds; population score/rank impact; real grievance network; validated error-history corpus; publisher pilot. |

## The overlooked student harms

Translation mismatch is only the visible layer. The proposed research should test these less visible ways multilingual students may be assessed differently:

1. **Construct drift:** the translated question tests vocabulary/English decoding or cultural familiarity instead of the intended science/math/subject competency.
2. **Distractor asymmetry:** a wrong option becomes obviously absurd, unusually plausible, or grammatically unlike the others in one language, changing item difficulty or answer cues.
3. **Qualifier polarity loss:** “least,” “except,” “not,” “only if,” “at least,” “approximately,” or a scope condition changes meaning while the nouns remain close.
4. **Quantity and notation drift:** digits, decimal separators, units, ranges, dates, signs, exponents, currency, symbols or table labels differ; embedding similarity can remain high.
5. **Hidden answer leakage:** the stem repeats an option’s wording, gives a grammar/gender/length clue, or one translation makes the key uniquely match the question.
6. **Referent/cultural mismatch:** a locally unfamiliar entity or example changes access to the question, even if a literal translation is accurate.
7. **Version and key lineage loss:** last-minute option editing/reordering breaks item IDs; a same-letter key is retained even though answer content moved.
8. **Subgroup measurement inequivalence:** score differences can arise from item functioning across language groups even when an item has no obvious literal translation error. This needs response data and psychometric expertise; text embeddings cannot establish it.
9. **Review burden and institutional opacity:** students may be expected to notice a mismatch during a timed test or appeal afterward, while publisher decisions and evidence trail are unavailable.
10. **Remedy inequity:** blanket bonus marks can advantage students who did not attempt or need a defective item. A detected defect must therefore be separated from the authorized remedy.

SameMark can directly prototype 2–7 and evidence workflow around 10. It can only surface hypotheses for 1, 8 and 9 until expert/student research and response data exist. It cannot fix language policy, instruction quality, test-centre access, a poor source question or a missing institutional remedy process.

## Evidence base and what it does/does not show

### India: examination papers and court records

- **NEET-UG 2018 Tamil versions:** the Supreme Court record describes 49 disputed Tamil questions, the Madras High Court’s blanket 196-mark award to Tamil-medium candidates, and the Supreme Court setting that remedy aside. It also reproduces examples such as a species term rendered as a different word. The lesson is both sides: translation errors are real and blanket remedies can create arbitrary outcomes. The judgment does not establish population-wide error rates or validate SameMark. [Supreme Court judgment, 22 Nov 2018](https://api.sci.gov.in/supremecourt/2018/25770/25770_2018_Judgement_22-Nov-2018.pdf)
- **Telugu Public Service Commission translation accountability:** a 2021 Supreme Court order records submissions that Telugu translation went directly to print without other quality checks and says accountability for correct regional versions matters, then issues notice. This is an interlocutory procedural order, not a final adjudicated finding about the underlying exam. [Supreme Court order, 23 Jul 2021](https://api.sci.gov.in/supremecourt/2021/15378/15378_2021_37_24_28715_Order_23-Jul-2021.pdf)
- **NTA’s own bilingual rules:** CUET/UGC-NET bulletins specify English/Hindi or language-specific formats, English-prevails clauses in some examinations, and item/key challenge processes. This institutionalizes a fallback burden on the candidate and makes pre-release validation relevant; it does not prove that the process is routinely defective. [CUET 2025 bulletin](https://exams.nta.ac.in/CUET-PG/images/ib-of-cuet-pg-2025.pdf), [UGC-NET June 2024 bulletin](https://ugcnet.nta.ac.in/images/information-bulletin-for-ugc-net-june-2024.pdf).
- **PARAKH Rashtriya Sarvekshan 2024:** the framework describes BIB/matrix booklet design and the logistical difficulty of translating, verifying, printing and distributing many forms across 20 languages. This exposes an overlooked *form/version combinatorics* problem: every language and booklet layout multiplies opportunities for drift. The survey framework does not indicate SameMark is used by PARAKH or that it could replace its QA. [PARAKH assessment framework](https://parakh.ncert.gov.in/themes/parakh/prs-files/Assessment_Framework_PARAKH_Rashtriya_Sarvekshan_07-11-2024.pdf).

### International practice

- **PISA:** OECD describes independent double translation, reconciliation, expert reviews and verification across 100+ language versions; it also analyzes measurement equivalence for multi-item scales. Technical standards require documented translation/adaptation verification. This validates that language adaptation is a serious QA process, while showing SameMark is only one possible review aid, not a substitute for psychometrics. [OECD PISA FAQ](https://www.oecd.org/en/about/programmes/pisa/pisa-frequently-asked-questions-faqs.html), [PISA 2025 Technical Standards](https://www.oecd.org/content/dam/oecd/en/about/programmes/edu/pisa/publications/technical-standards/PISA_2025_Technical_Standards.pdf).
- **IEA assessment standards:** independent verification should preserve item meaning, reading level, difficulty and likelihood of other correct answers; deviations such as incorrect option ordering or a translation that changes answerability can affect results. [IEA Technical Standards](https://www.iea.nl/sites/default/files/2025-06/IEAs-Technical-Standards.pdf).
- **UNESCO/UNICEF multilingual assessment guidance:** assess learners’ content knowledge while recognizing language choices and multilingual repertoires; mother-tongue and bilingual assessment can distinguish subject understanding from language decoding. [UNESCO/UNICEF guidance, 2024](https://www.unesco.org/en/articles/guidance-classroom-based-assessment-multilingual-learners-assessing-languages-literacies-and).

### BharatGen data

BhashaBench-Multi provides a potentially valuable licensed source of multilingual MCQ material (CC BY 4.0, four domain tracks and 22 Indian languages + English). Its dataset card says multilingual versions were machine-translated and the quality evaluation pipeline used Param-2-17B and GPT-OSS-120B as an LLM-as-judge. Therefore it is **not independent gold truth and fails a strict interpretation that no other AI model touched any benchmark lineage**. Use only as a separately labeled inherited-data development track if organizers confirm it is allowed; never use its upstream evaluation label as SameMark truth. [BharatGen dataset card](https://huggingface.co/datasets/bharatgenai/BhashaBench-Multi).

### Winners of similar hackathons

Verified Devpost pages establish awards and project claims, not a causal account of judges’ scores. Their model stacks must not transfer into SameMark.

| Winner | Verified signal | Adaptation to SameMark |
|---|---|---|
| [Dasko](https://devpost.com/software/dasko-gxvzie), GenAI Zürich Hack Winner | Tests teaching material through responses from simulated learners. | Seek divergent interpretations and score ambiguity. For SameMark, use human-authored hard cases and deterministic alternative mapping analysis, not simulated AI students/LLMs. |
| [Conduit](https://devpost.com/software/conduit-sbq7go), TritonHacks 26 First Prize | Acknowledges ambiguous lip-reading and displays candidate readings for user choice. | Preserve competing mappings and make abstention a successful state; reviewer, not model, decides. |
| [Transcribify](https://devpost.com/software/transcribify-xli0no), ConHacks 2023 Third Prize | Starts with a concrete classmate’s English-comprehension barrier. | Explain a specific student consequence with provenance and show the full review action; do not add its translation/transcription APIs. |
| [EmoLens](https://devpost.com/software/emolens), IncludAI Grand Prize | Gives affected users agency, accessible presentation and user-controlled interpretation. | Make bilingual reviewers’ authority and accessible evidence export central; no dual-model pipeline or emotional inference. |

A known adjacent product, Exam Proof, explores student-simulation for item clarity/leakage but is not treated as a verified winner. Winning systems are inspirations, not evidence that a corresponding feature guarantees awards.

## Competitor and market-gap analysis

| Existing approach | What it appears to cover (based on public materials) | Remaining hypothesis, not a claim of exclusivity |
|---|---|---|
| **ToolsFYI answer-key version consistency audit** | Compares versions using supplied/shared choice IDs and key identity. | Lost/unreliable IDs after edits may need recovery from cross-language text; SameMark’s key-blind semantic correspondence and score counterexample can be tested for value in that niche. If stable IDs exist, deterministic ID comparison is simpler and preferable. |
| **MockSetu bilingual authoring guidance** | Links versions and recommends structural checks/manual proofreading. | Semantically compare final imported exports where the original link is gone; measure reviewer time and misses against the manual workflow. |
| **PATAMDE / human proofreading checklists** | Explicitly tell editors to compare meaning, option order and answer letter. | Automated prioritization/evidence capture might reduce work. Manual checklists are a strong baseline; no time saving is established. |
| **Pareeksha assessment QA** | Advertises independent solving, language checks, reviewer queues and rescore support. | SameMark focuses on a key-independent *cross-language option mapping + scoring invariance witness*. Public documentation does not prove competitor lacks this; run a real comparative task before differentiation claims. |
| **NTA/CUET/UGC challenge channels** | Published answer key and candidate objection windows; rules often designate a final language. | Candidate appeals occur after administration; SameMark aims at editor QA before publication. It does not replace official challenges or establish legal remedy. |
| **PISA/IEA/PARAKH QA** | Multi-stage professional translation verification and psychometric review. | Small publishers or practice-test editors may need inspectable lightweight preflight. This is a hypothesized underserved workflow, not proof of unmet demand. |
| **Question-bank/content platforms** | Item IDs, authoring, booklet generation, answer keys. | Final-export “drift after IDs break” can be explored; if they retain stable item/choice IDs and robust translation review, SameMark’s advantage may disappear. |

**Market gap hypothesis:** a portable, post-export bilingual QA layer that can inspect a flattened two-language MCQ even when stable choice IDs are absent, finds meaning correspondences without answer-key leakage, displays ambiguity/hard negatives, and demonstrates a conditional scoring divergence. Who needs it, how often IDs are lost, willingness to pay, and adoption are all unvalidated. There is no verified global novelty or patent clearance.

## 20 candidate USPs

Scoring is an editorial comparison only: originality, India impact, technical depth, feasibility and demo each rated 1–5 (maximum 25). It is **not** a hackathon score, empirical validation or probability of winning. Official judging dimensions are discussed separately below.

| # | Candidate USP | Evidence and proposed mechanism | Measurable acceptance criteria for a pilot | Limitation / differentiation risk | Editorial total |
|---:|---|---|---|---|---:|
| 1 | **Key-blind bilingual score-invariance witness** | Court cases show translation/key consequences; tools compare key versions with IDs. Align choices without keys, then show which matched responses receive different credit. | On locked, reviewed cases: report mapping exact match, conflict precision/recall/F1, false flags on correctly re-keyed controls; 0 false “clear” decisions on critical minimal pairs is a proposed safety gate. | Existing core behavior; direct product distinction not yet proven. | 23 |
| 2 | **Silent construct-drift radar** | PISA/UNESCO stress same competence/cognitive process, not literal words. Use Param 2 cross-language stem/option geometry plus reviewer-selected skill/intent tags and deterministic mismatch cues; surface review candidates. | Two bilingual subject experts rate flagged examples; report precision/recall for reviewer-defined construct drift, by pair and subject. Target >0.80 precision at a declared review budget is a test goal, not a claim. | Embeddings cannot infer constructs; psychometric validity and domain labels need experts. | 22 |
| 3 | **Distractor parity and answer-cue audit** | PISA standards explicitly warn that key/distractor length and attractiveness should not change or reveal answers. Compare option-to-stem cosine ranks, token length/readability proxies, grammatical/format cues and translations; reviewer labels only. | On manually reviewed items: cue/distractor-change detection precision and recall; report per language and source; compare to deterministic-only baseline. | Cosine-to-stem is not leakage proof or distractor quality; reading level requires validated tools/humans. | 22 |
| 4 | **Adversarial qualifier / number / unit sentinel** | NEET examples and international standards highlight small word changes; existing checks cover only selected terms/stem quantities. Expand transparent multilingual lexicons, digit normalization, units/symbols, ranges and scope. | 100% detection of deliberately injected known deterministic changes in supported lexicons; separate miss rate on human-authored paraphrases; lexicons reported per language. | Narrow coverage; 100% only applies to injected rule-covered tokens, not real semantic changes. | 22 |
| 5 | **Multi-mapping “who gains credit?” ambiguity triage** | Conduit winner lesson: present plausible interpretations; current engine already tracks near-best assignments and score outcomes. Rank review by whether alternatives change credit. | On cases with multiple expert-accepted mappings, measure top-priority review recall and review minutes per adjudicated defect. | Alternatives arise from an uncalibrated margin and embeddings; do not simulate student populations. | 22 |
| 6 | **One-click bilingual paper parity gate** | Existing CSV audit handles up to 200 pairs and records review completeness. Upgrade around parity evidence cards and only pass when every scoped row is resolved. | Completion rate, failed/incomplete API batch recovery, reviewer agreement and time-to-close; zero unresolved rows hidden as complete. | Paper is only as representative as input; “complete” is not “fair.” | 22 |
| 7 | **Version-lineage break detector** | MockSetu/ToolsFYI prior art uses linked IDs; final PDFs/CSVs can lose links. Compare successive approved versions and identify option movement/key lineage. | Exact detection of controlled option edits/shuffles; false change rate on format-only changes; confirm against deterministic diff baseline. | If trusted IDs/workflow exist, stable IDs are better. PDF/image/OCR excluded for now. | 21 |
| 8 | **Counterfactual remedy guardrail** | NEET judgment set aside blanket 196 marks; current lab already shows re-key/drop/universal-credit arithmetic. Add item response-pattern templates only if supplied and authorized; compare remedy consequences transparently. | Arithmetic independently rechecked; report score changes under each explicit policy and affected response categories. | No candidate-level data without authorization; not legal advice or remedy recommendation. | 21 |
| 9 | **Unanswerable-equivalence / no-counterpart abstention** | Bijections currently force all four choices to map. Permit a no-counterpart state and show when one side’s option cannot be paired. | Precision/recall and abstention coverage on reviewed incomplete/duplicate-option cases; no forced mapping on known no-equivalent controls. | Strong method risk; changing 24-bijection model requires product engineering and careful benchmark. | 21 |
| 10 | **Cross-script option identity reconstruction** | India-specific many-script setting; Param 2 operates cross-lingually; reconstruct option identities after Romanization/transliteration/line-wrapping or reordering. | Mapping exact match per pair/script and explicit rate of abstention; baselines: position and keyword. | Need authentic multilingual pairs; scripts do not guarantee language coverage or quality. | 21 |
| 11 | **Examiner “two translators disagree” review queue** | PISA independent double translation/reconciliation. SameMark can group reviewer annotations and show unresolved semantic edges rather than decide. | Inter-reviewer agreement, disagreements caught before finalization, time per item. | Requires two human reviewers and workflow adoption; not a replacement for professional translation. | 20 |
| 12 | **Student-view “what does this ask me to do?” parity card** | UNESCO multilingual learner guidance: assess content knowledge, not language decoding. Reviewer tests whether item asks same action/competency and records student-facing barriers. | Structured reviewer agreement and supervised student comprehension comparison, without exposing live stakes. | User study/ethics access required; embedding cannot model lived comprehension. | 20 |
| 13 | **Version-safe booklet shuffle simulator** | SameMark already distinguishes shared keys from independently keyed booklets. Simulate random layouts and verify key propagation deterministically. | Exhaustive layout/key correctness over all 24 permutations and fault injections. | Mostly deterministic software; useful reliability feature, modest semantic novelty. | 20 |
| 14 | **Language-pair risk ledger** | PARAKH documents 20-language operational complexity; benchmark exposes uneven evidence. Track review burden, issue categories and confidence by language pair, never national prevalence. | Per-pair counts and uncertainty; held-out coverage; disclosure of minimum n. | Needs adequate data, privacy and uncertainty; aggregate sample isn’t prevalence. | 20 |
| 15 | **Bilingual item red-team set** | Dasko’s learner disagreement inspiration; create human-authored near-miss cases (negation, units, role reversal, distractor leakage). | Release licensed cases and baseline scores; all labels independent of Param outputs. | Dataset contribution not enough alone; reviewer labor and licensing. | 20 |
| 16 | **Accessible reviewer evidence export** | EmoLens keeps affected user in control; provide bilingual side-by-side, keyboard-accessible audit card, source locator and editable human conclusion. | Accessibility checklist/manual task completion; reviewer can locate source and resolve item without hidden state. | UX differentiation is copyable; maintain accessibility testing. | 19 |
| 17 | **Cross-paper error memory with provenance** | Reuse a verified prior correction for repeated item/version, only if exact source/version fingerprints match. | Precision of duplicate retrieval and zero stale correction application on changed-version controls. | Requires corpus rights and governance; same topic is not same item. | 19 |
| 18 | **Appeal-ready evidence packet for students** | Court records show post-exam disputes; export exact versions, keys, mapping, reviewer decision and public rule provenance. | Completeness against a defined evidence checklist; report time to assemble packet. | Legal risk/privacy and does not file/advise; avoid affecting exam security. | 19 |
| 19 | **Source-question vs adaptation drift graph** | PISA adaptation documentation: connect item source, variant, reviewer notes, approved differences and final export. | Every final item traces to a source/version or explicitly labels independent item; missing lineage detection. | Needs upstream authoring integrations; ordinary version control is a baseline. | 19 |
| 20 | **Controlled fairness counterexample builder** | Let reviewer select a confirmed pair and scoring policy to show one response pattern where credits diverge, plus a valid-shuffle control. | Independently verify arithmetic for all 24 patterns; judges can see the exact assumptions and counterexample. | It illustrates possible divergence, not likely population harm or legal unfairness. | 22 |

### Caveat on scores

Candidate scores order ideas for discussion; they are not objective evidence or judge predictions. Items 2–4 and 9–12 expand into features requiring validation. Items 1, 5, 6, 8 and 20 benefit most from existing code. Items 7 and 19 need input lineage/integration. The cleverest extension is not automatically best: overclaiming construct fairness could reduce credibility.

## Shortlist: top five

1. **Key-blind bilingual score-invariance witness** — strongest fit to existing code, judge-friendly demonstration and direct student mark consequence. Build evidence with independent labels; narrow novelty to lost/untrusted item-option identity, not all exam QA.
2. **Silent construct-drift radar** — responds to a deeper hidden harm. Keep as expert-review flag candidate; no model-only construct claim.
3. **Distractor parity and answer-cue audit** — overlooked cause of language-group difficulty differences. The international literature establishes relevance, but SameMark needs reviewer labels and likely a psychometric partner.
4. **Adversarial qualifier/number/unit sentinel** — concrete, transparent, deterministic augmentation of Param 2 and excellent negative-control demo. Language support must be enumerated.
5. **Multi-mapping ambiguity triage** — turns uncertainty into a useful queue and protects against fluent wrong mappings. Requires threshold calibration.

## Recommended top three

### 1. Build now: Parity Evidence Card + prioritization

For each item, show the exact pair that makes the result actionable: proposed mapping; all materially plausible alternatives; whether each changes marks; source/version; deterministic critical-token checks; reviewer disposition and explanation. Sort first by an uncertainty whose resolution changes credit. Preserve the original UI. This sharpens the current product and creates a compelling, credible demo.

**Success criteria:** all reviewer-approved clear test cases have a visible mapping; every critical unsupported case abstains/requires review; score replay matches an independently implemented arithmetic oracle across all key positions/permutations; no keys enter the matching path/API; reviewer agreement/time are measured. “Zero missed defects” can only be stated for the frozen finite test set if attained.

### 2. Prototype: Silent construct/distractor drift flagging

Use only Param 2 cosine comparisons and deterministic features to surface candidate differences in stem-to-option relations, distractor strength cues and likely answer leakage. Present evidence and request a bilingual subject expert’s judgment. Avoid auto-scoring difficulty or fairness.

**Success criteria:** pre-register a small reviewer study; blind two subject reviewers to SameMark flags, compare against their own judgments; publish raw n, precision/recall/F1 and language/subject split; keep unresolved cases as unresolved. If reviewers cannot agree, stop treating the label as ground truth.

### 3. Research: Cross-language assessment parity benchmark

Create SameMarkBench with distinct base items, official/public material where rights permit, licensed material with lineage disclosed, manually authored minimal pairs, deterministic injected variants, independent bilingual labels and held-out splits. The requested target of 300 cases is a target, not a current asset. A small, clean benchmark is better than inflated correlated variants.

**Success criteria:** minimum 300 *base items* only when all have complete citations, rights basis, language pair, two-reviewer or adjudicated labels and frozen source-group splits; otherwise report actual N. Compare keyword-only, Param 2-only and Param 2 + deterministic on identical held-out cases. Report exact mapping accuracy, pair metrics, conflict P/R/F1, abstention, false flags and language-wise raw counts with intervals. Never call accuracy on injected variants “exam prevalence.”

## One signature breakthrough USP

> **SameMark detects when a multilingual exam can silently change what an option means, what it takes to choose it, or how it earns marks—then shows the reviewer a source-linked, key-blind mapping, the competing interpretations, and the exact conditional scoring counterexample. It refuses to certify equivalence when evidence conflicts.**

This is a synthesis rather than an unrelated product pivot:

- **Param 2** finds cross-language semantic candidates.
- **Deterministic checks** expose qualifiers, quantities, units, duplicate choices and formatting cues that similarity can overlook.
- **One-to-one assignment** prevents independent nearest-neighbour reuse.
- **Key-blind separation** limits answer-key leakage into mapping decisions.
- **Counterexample replay** translates mapping risk into the exact mark consequence.
- **Alternative mappings and abstention** make uncertainty visible.
- **Human review and version provenance** leave authority with bilingual subject experts.
- **Paper-level aggregation** reveals review workload without pretending a completed checklist proves fairness.

The distinction is a *workflow and evidence design hypothesis*, not new embedding math or an exclusive product category. Make the nearest baseline be a competent manual/proofreading/ID-linked process, not a chatbot strawman.

## Official judging alignment (no invented weights)

BharatGen’s public event page lists usefulness/India service, end-to-end functioning, result quality, and clarity of explanation. It does not publish numeric weights. The technical rules say Param 2 Embedding is the only AI model in the product, prohibit other embedding/LLM/reranker calls and require listing every model call. A 99+/100 result is not a verifiable target under that public rubric.

| Official dimension | Winning evidence to prepare | Current state / gap |
|---|---|---|
| Useful; serves India | Precisely sourced exam problem; show one bilingual pair and the candidate-relevant mark risk; keep a student-centered impact narrative without prevalence inflation. | Strong motivation; no representative incidence or student/publisher pilot. |
| Works end to end | Import final bilingual items → confirm stems → Param 2 proposal → view ambiguity/evidence → human resolve → replay → export a complete audit. | Core local workflow exists; new benchmark absent and full browser workflow must be verified. |
| Results quality | Frozen independent labels, hard negatives, ablations, raw outputs, language-wise errors, abstentions and confidence intervals. | Current 16-case live smoke only; thresholds uncalibrated. |
| Clearly explained | Explain what Param 2 sees, what it does not see (keys/reviewer decision), how cosine/bijection/replay work, and where human judgment is mandatory. | README disclosures are good; a concise reproducible SameMarkBench package remains to build. |
| Model compliance | Single fixed Param 2 embedding integration; ordinary Python for cosine, combinations, checks and statistics; disclose every connection/analysis call and cache. | Existing repo audit shows one Param 2 endpoint; preserve this boundary in future benchmark. |

**Internal planning rubric** (optional only): 20 points each for user/problem evidence, end-to-end reliability, independently measured quality, technical clarity/compliance, and responsible human workflow. A score should be assigned only after evidence review; it is not the official rubric and not a forecast.

## Technical implementation plan (approval required before code changes)

1. **Freeze task labels:** four-choice option mapping, stem equivalence, key mode, and injected score-conflict state. Permit `ambiguous`, `no counterpart`, `non-equivalent stem` and `not assessable`; do not force a bijection label.
2. **Build provenance ledger:** source URL/title/date/license/page/hash. Download through a permitted channel; retain copyright-sensitive excerpts only when allowed. Exclude secure/live papers and candidate personal data.
3. **Recruit bilingual reviewers:** two independent language-pair reviewers plus subject expertise where needed; keys hidden during semantic labels. Adjudicate disagreements. Store label origin/reviewer count.
4. **Develop variants deterministically:** original, option permutation with correct key movement, stale-key injection, distractor-only permutation, negation/quantity/unit minimal pairs authored by people; tag all injections and preserve parent IDs.
5. **Freeze splits by base question:** development/calibration/test; related translations/layouts all remain in one split. Hash manifest before tuning.
6. **Implement isolated baselines:** deterministic bilingual keyword/glossary; Param 2 cosine assignment only; Param 2 plus declared deterministic flags and abstention. No translation API or external AI. No external model in evaluation labels. The only product model call remains BharatGen Param 2 Embedding.
7. **Record reproducible results:** per-case expected output, Param 2 raw similarity matrix/prediction, hybrid flags/status, call/cache counts, latency and errors. Keep key/vector secrecy and respect text redistribution rights.
8. **Report metrics:** accuracy, option-pair precision/recall/F1, conflict P/R/F1, false positives on valid controls, abstention and selective performance, language pair × phenomenon tables, raw denominators and confidence intervals. Cluster bootstrap or parent-level aggregation by base item.
9. **Run reviewer study:** blinded evaluation of whether cards speed review without reducing detection. Compare to stable IDs and a manual checklist. Publish no time-saving claim before measurement.
10. **Demo one failure and one clean control:** a real sourced/cited public exemplar where permitted or a clearly labeled synthetic reconstruction; then an independent-booklet shuffle where key moves with meaning. Show a hard negative and abstention.

### Proposed minimum acceptance gates (untested)

- Zero model/key coupling: matching code and API payload contain no answer key; audit this with test doubles/static inspection.
- Arithmetic oracle: 100% agreement across exhaustive 4-option mappings/key combinations (finite deterministic coverage, not semantic accuracy).
- On locked clear mapping test: report target ≥90% exact mapping, but publish the actual outcome regardless; if below target, narrow scope.
- Conflict detection: report precision/recall/F1 plus 0 false positives on the finite valid-shuffle controls as a desired gate, with uncertainty and sample size—not as deployment safety proof.
- Abstention: every ambiguous/non-equivalent gold item should be reported as referral/abstention; target ≥90% referral recall is a design target.
- Language claims: only pairs with adequate independent test examples may be claimed. Never extrapolate to all 22 languages.
- User benefit: claim reduced review time only after a counterbalanced editor task study with manual baseline and error rates.

## Prior-art and limitation statement

This research is a focused public-web/document review, not exhaustive patent search, user study, procurement study, market sizing, competitor hands-on test or proof of novelty. The candidate workflow overlaps with assessment authoring and manual proofreading, and semantic matching itself is established. ToolsFYI already checks answer-key versions when choice IDs exist. PISA/IEA/PARAKH operate comprehensive translation and measurement QA far beyond SameMark. Pareeksha’s published capabilities overlap some assessment checks. Exact private capabilities are unknown. No patentability or freedom-to-operate claim is made.

## Sources (verified pages)

- [BharatGen Embeddathon — rules, judging criteria, current deadline/status](https://bharatgen.com/events/embeddathon/). Live page read 17 Dec 2026; page says the deadline is 9 pm IST and top ten demos/winners announcement follows. Event judges usefulness/India, end-to-end working, result quality, explanation; Param 2 only AI model.
- [BharatGen submission form](https://bharatgen.com/events/embeddathon/submissions/). Required project/user/language/source links and declaration. The live submission deadline makes this a retrospective research deliverable if not already entered.
- [BharatGen BhashaBench-Multi dataset card](https://huggingface.co/datasets/bharatgenai/BhashaBench-Multi). CC BY 4.0; machine translation and Param-2-17B/GPT-OSS-120B judge provenance; see ethical/license caveat above.
- [CBSE v. T.K. Rangarajan, Supreme Court (2018)](https://api.sci.gov.in/supremecourt/2018/25770/25770_2018_Judgement_22-Nov-2018.pdf).
- [Supreme Court Telugu translation order (2021)](https://api.sci.gov.in/supremecourt/2021/15378/15378_2021_37_24_28715_Order_23-Jul-2021.pdf).
- [NTA CUET-PG 2025 bulletin](https://exams.nta.ac.in/CUET-PG/images/ib-of-cuet-pg-2025.pdf); [NTA UGC NET June 2024 bulletin](https://ugcnet.nta.ac.in/images/information-bulletin-for-ugc-net-june-2024.pdf).
- [PARAKH Rashtriya Sarvekshan 2024 assessment framework](https://parakh.ncert.gov.in/themes/parakh/prs-files/Assessment_Framework_PARAKH_Rashtriya_Sarvekshan_07-11-2024.pdf).
- [OECD PISA 2025 Technical Standards](https://www.oecd.org/content/dam/oecd/en/about/programmes/edu/pisa/publications/technical-standards/PISA_2025_Technical_Standards.pdf); [OECD PISA multilingual comparability FAQ](https://www.oecd.org/en/about/programmes/pisa/pisa-frequently-asked-questions-faqs.html); [IEA technical standards](https://www.iea.nl/sites/default/files/2025-06/IEAs-Technical-Standards.pdf).
- [UNESCO/UNICEF assessment of multilingual learners guidance](https://www.unesco.org/en/articles/guidance-classroom-based-assessment-multilingual-learners-assessing-languages-literacies-and).
- [Dasko](https://devpost.com/software/dasko-gxvzie), [Conduit/TritonHacks 26](https://devpost.com/software/conduit-sbq7go), [Transcribify/ConHacks](https://devpost.com/software/transcribify-xli0no), [EmoLens/IncludAI](https://devpost.com/software/emolens).
- [ToolsFYI exam answer-key version audit](https://www.toolsfyi.com/tools/education-tools/exam-answer-key-version-consistency-audit), [MockSetu bilingual authoring guidance](https://mocksetu.in/blog/how-to-create-a-bilingual-hindi-english-online-test), [Pareeksha public QA claims](https://pareeksha.in/accuracy), [PATAMDE proofreading guidance](https://patamde.net/blog/bilingual-question-paper-proofreading).

