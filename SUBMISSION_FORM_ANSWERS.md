# SameMark — ready-to-copy submission answers

Replace each `[PENDING: ...]` item using the team's verified details. Do not submit placeholders.

**Project name**

SameMark — Same meaning. Same mark?

**Problem statement / use case**

When an examination is offered in multiple languages or booklet layouts, translated options and answer-key positions can diverge. A reviewer may have to inspect many pairs manually, and a position-only key comparison can miss a meaning-preserving reorder. SameMark compares three or more four-option language editions as a graph, finds when proposed option mappings fail to compose across versions, and conditionally checks answer-key lineage for a human reviewer.

**What does the project do?**

SameMark sends each version's stem and four options to BharatGen Param 2 Embedding, ranks the 24 possible one-to-one option assignments for every language pair, and uses deterministic code to check mapping cycles and (if supplied) whether keys point to the same proposed option identity. It exposes matrices, alternatives, uncertainty and cycle witnesses in an exportable audit. Keys are processed after embedding and never sent to the model. A bilingual human reviewer decides whether the versions match; SameMark does not certify fairness or recommend a remedy.

**Intended users**

Examination authorities, assessment and quality-assurance teams, bilingual subject-matter reviewers, translators and examination administrators.

**What is novel about it?**

The workflow checks whether pairwise cross-language option alignments compose across three or more versions, then traces answer keys through the proposed mapping without exposing them to Param 2. It displays cycle contradictions and competing alignments instead of forcing one “fairness” score, and exports the assumptions for human adjudication. This is an anomaly-localization mechanism, not proof that one translation is wrong.

**Future plans**

Build an independently reviewed multilingual benchmark; expand beyond four-option pairs; validate language-specific structural checks; measure latency and mapping/conflict metrics on real authorized Param 2 calls; and add a secure, deployed reviewer workspace only after privacy, access control and evaluation requirements are addressed.

**Languages tested**

English, Hindi and Bengali appear in the new synthetic three-language live workflow check. This verifies that one real Param 2 API request and the Version Mesh route execute; it does not validate translation quality or accuracy for these languages. The existing 16-case benchmark uses authored English–Hindi fixtures and constructed labels, so model performance is **not independently measured**.

**Evaluation results**

Offline engineering suite: 35/35 tests passed using deterministic logic and synthetic vectors, including mesh cycle consistency. Fresh live Param 2 smoke run: 16/16 exact option mappings; 4/4 constructed stale-key conflicts detected; 0 false positives across 12 constructed controls. This run used four developer-authored English/Hindi base items repeated in four layouts; labels are constructed, cases are correlated and not independently adjudicated. Eleven of 16 cases received human-review or unresolved-wording statuses, plus other review flags. A separate synthetic English/Hindi/Bengali Version Mesh API check returned three mappings, no cycle conflict, and one ambiguous pair that correctly triggered “Review required”; it sent 3 new stems and reused 12 cached option vectors. These are workflow smoke results, not validated accuracy. Raw outputs and metrics are in `evaluation/live-results/2026-12-17-connected-rerun/` and `evaluation/live-results/2026-12-17/version-mesh-live.json`.

**Public GitHub repository**

https://github.com/Ananya6Daitkar/Bharatgen

**Live demo URL**

[PENDING: public deployment URL; local development server is not a live demo]

**Presentation URL**

[PENDING: verified presentation link]

**Team name**

[PENDING: exact registered team name]

**Team members (names for certificates)**

[PENDING: each member's full name exactly as it should appear on a certificate]

**Team lead contact / background / attendance / age declarations**

[PENDING: complete directly in the official form using each participant's consented, accurate details]

**Event API key**

Enter only in the official event form if required. Do not place it in this repository, README, presentation, issue tracker or public demo source.

**Model declaration**

The product's only AI model integration is BharatGen Param 2 Embedding. No other model/API or substitute embedding fallback is used. Similarity calculations, permutations, validation, scoring replay and remedy scenarios are deterministic application code.
