# SameMarkBench — benchmark and data acquisition plan

## Status (17 December 2026)

**300 validated multilingual test cases are not yet available.** This repository currently contains 16 live Param 2 smoke variants from four developer-authored English–Hindi option sets, plus a public historical case reconstruction. Neither is a 300-item independent benchmark. The execution environment has no network/DNS access to download source files, no `datasets` or `huggingface_hub` package, no local BharatGen dataset cache, and no bilingual annotator records. Therefore no cases are being fabricated or presented as validated. The current 16 run remains unchanged and must not be relabeled as SameMarkBench.

This folder specifies an auditable benchmark build. The requirement is **300 base items** (not 300 correlated permutations), with native source-language text, explicit provenance, one independently verified gold alignment/label per base item, and separately generated test variants. Each variant is a derived observation and must be grouped with its base item in all splits and statistics.

## Why labels must be independent

SameMarkBench's target is correspondence of answer meaning and, conditional on that correspondence, whether a scoring rule awards different credit to equivalent choices. Gold alignment must be established without Param 2 outputs and without using the answer key to infer the mapping. A key-blind bilingual annotator records four paired choices, ambiguous/non-equivalent pairs, stem equivalence, language, reviewer identity pseudonym, adjudication, and confidence. A second independent reviewer adjudicates every disagreement and a predeclared sample of agreements. Preserve abstain/ambiguous as a valid label. Do not claim examiner truth from a court narrative alone.

## Candidate data sources and safe use

1. **BharatGen BhashaBench-Multi** — public dataset card says CC BY 4.0, 22 Indian languages plus English, MCQ format, and machine-translated multilingual forms. The card also explicitly says quality evaluation used an LLM-as-judge pipeline powered by GPT-OSS-120B and Param-2-17B. Thus it is licensed and potentially useful as *inherited data*, but it does not satisfy a strict provenance requirement that no other AI model was used anywhere in the data lineage. Any derived subset must be clearly labeled inherited, retain dataset IDs and citations, and never treat the upstream model-judge output as our gold label. Obtain organizer interpretation before claiming this benchmark meets a literal “only AI model” rule; do not include it in the primary independently labeled test score unless the intended scope is confirmed.
2. **Public Indian exam papers and official keys** — use only official public releases whose terms permit redistribution or store a manifest with citation, page/item locator, source hash and retrieval date while avoiding republishing copyrighted full text without permission. An exam paper and key establish original content/key, not bilingual equivalence. Each language pair still needs independent bilingual expert labels. Court records can establish a reported dispute and selected wording, but should not be treated as a representative dataset or blanket ground truth.
3. **Deterministic controlled variants** — from a verified base item, create permutations and independently choose whether the key is intentionally stale, correctly moved, or unchanged. These label *the injected transformation* exactly; they do not validate the source translation or prove an actual historical marking error. Mark every row `variant_origin=deterministic_injection` and retain the parent ID.

## Case schema

Store JSONL/CSV rows with: `case_id`, `base_item_id`, `variant_id`, `origin` (`official_exam`, `court_case_excerpt`, `licensed_dataset`, `manual_synthetic`), `source_title`, `source_url`, `retrieved_at`, `license_or_use_basis`, `source_locator`, `source_sha256`, `language_a`, `language_b`, `stem_a`, `stem_b`, `choices_a[4]`, `choices_b[4]`, `gold_mapping` (A-index to B-index or null/ambiguous), `stem_equivalent`, `critical_change_tags` (negation, quantity, unit, entity, relation, scope, qualifier, distractor, option-order), `key_a`, `key_b`, `key_mode`, `injected_fault`, `label_origin`, `review_count`, `adjudication_status`, `split`, and `notes`. Never include candidate identity, unreleased questions, API keys, or hidden exam materials.

## 300-case acquisition target (a target, not current inventory)

- 120 distinct official/public bilingual base items, across at least four Indian language pairs, subject to rights/provenance and manual labels.
- 60 distinct licensed BharatGen benchmark items, only if event/compliance interpretation allows their upstream model-assisted lineage; explicitly report separately.
- 60 source-linked historical/court or public case-derived items, only where the record actually provides enough text to reconstruct both versions; never invent missing translations.
- 60 manually authored bilingual minimal-pair/robustness items by qualified human authors, labeled by a second bilingual reviewer. Deterministic transformations may produce controlled child variants, but do not inflate this base count.

If any quota cannot be sourced and reviewed, leave it unfilled and report the actual count. A smaller valid benchmark is preferable to a nominal 300 with guessed labels. Seek two native-language reviewers per language pair and subject experts for domain-specific items; record conflicts, allow abstention, and publish language-wise coverage.

## Split and leakage control

Split by `base_item_id` before making variants: development 60%, calibration 20%, locked test 20%, stratified by source and language pair. No translated/ordered/stale-key child of a base item may cross splits. Keep case law and source exams out of development if they are used for the public demo. Freeze the test manifest and SHA-256 before threshold selection. Labelers do not see model outputs, keys, or injected-fault assignments while establishing semantic mappings.

## Systems to compare (same cases, same gold, no other AI)

- **Keyword-only:** NFC normalization, deterministic token/character overlap and bilingual glossary only where a human supplied it; maximum-weight one-to-one assignment by exhaustive 24 permutations. No translation, external model or generative labels.
- **Param 2-only:** obtain embeddings solely from the approved Param 2 endpoint/model; cosine similarities; exhaustive one-to-one assignment. No additional deterministic guards or lexical features.
- **Param 2 + deterministic:** same Param 2 matrix plus transparent language-aware checks for exact normalized matches, negation/quantifier/number/unit/date/symbol mismatches, duplicate options, low margin, low weakest edge, non-equivalent stems, and ambiguity. Rules can force review/abstention; they cannot silently replace a human label or assert correctness.

Record implementation version, model identifier, endpoint, date, per-case input IDs/hashes, cache/new-call counts, latency, output matrix and mapping, abstentions/errors. Only aggregate publicly when content rights allow; keep raw copyrighted texts out of the public repository if redistribution rights are unclear.

## Metrics (computed on locked test)

Report exact permutation accuracy and per-option pair precision/recall/F1; macro and micro conflict-detection precision/recall/F1 from the injected scoring-conflict labels; false-positive rate on clean and correctly re-keyed controls; abstention rate and selective accuracy; and language-pair strata with raw `n`, counts and Wilson 95% confidence intervals. For sparse language pairs report “insufficient cases,” not a comparative claim. A flagging system should report review burden/coverage beside recall. Do not average correlated child variants as independent observations; primary uncertainty uses base-item grouping/bootstrap or one parent-level outcome.

## Current evidence

The actual live Param 2 record remains `live-results/2026-12-17/`: 16/16 mappings and 4/4 injected stale-key variants flagged, with 0/12 false flags on constructed controls. It represents four developer-authored English–Hindi base items repeated across four layouts, with constructed rather than independent labels. It is smoke evidence only. There are no measured Keyword-only or Param 2 + deterministic locked-test scores and no language-wise benchmark results. See `REPORT.md` for the exact run boundary.

## Source register

- BharatGen, [BhashaBench-Multi dataset card](https://huggingface.co/datasets/bharatgenai/BhashaBench-Multi), read 17 Dec 2026: CC BY 4.0; 22 Indian languages + English; machine-translated variants; upstream Param-2-17B/GPT-OSS-120B LLM-as-judge lineage. Use as inherited data only and retain this note.
- Supreme Court of India, [CBSE v. T.K. Rangarajan, Civil Appeal 11230/2018, 22 Nov 2018](https://api.sci.gov.in/supremecourt/2018/25770/25770_2018_Judgement_22-Nov-2018.pdf): court record discusses 49 challenged Tamil NEET translations, a High Court's blanket 196-mark direction and Supreme Court's setting aside of that remedy. Useful for problem context and limited source-derived exemplars, not 49 independently gold-labeled cases.
- Supreme Court of India, [order dated 23 Jul 2021 on Telugu translation accountability](https://api.sci.gov.in/supremecourt/2021/15378/15378_2021_37_24_28715_Order_23-Jul-2021.pdf): records submissions about translation quality review and issues notice; it is an interlocutory order, not a final finding.
- OECD, [PISA 2025 Technical Standards, translation and verification](https://www.oecd.org/content/dam/oecd/en/about/programmes/edu/pisa/publications/technical-standards/PISA_2025_Technical_Standards.pdf): requires language-equivalent versions and documented adaptation/verification processes.
- OECD, [PISA FAQ: cross-language comparability](https://www.oecd.org/en/about/programmes/pisa/pisa-frequently-asked-questions-faqs.html): describes independent double translation, reconciliation, verification, expert reviews and measurement-equivalence analysis.
- NCERT/PARAKH, [Rashtriya Sarvekshan 2024 assessment framework](https://parakh.ncert.gov.in/themes/parakh/prs-files/Assessment_Framework_PARAKH_Rashtriya_Sarvekshan_07-11-2024.pdf): documents multi-booklet/BIB design and practical translation, verification, printing and distribution challenges across 20 languages.

## Reproduction

After the benchmark data and independent labels are legitimately acquired, implement a separate `same_mark_bench.py` runner that reads the frozen case manifest and only calls the existing Param 2 adapter for the Param-only tracks. Keyword and rule tracks must be offline and deterministic. Emit `actual_outputs.jsonl`, `metrics.json`, and an environment/run manifest. Do not call the API when no valid key is configured; record the run as `NOT_RUN`, never as zero-error.
