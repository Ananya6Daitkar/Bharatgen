# SameMark — ready-to-copy submission answers

Replace each `[PENDING: ...]` item using the team's verified details. Do not submit placeholders.

**Project name**

SameMark — Same meaning. Same mark?

**Problem statement / use case**

When an examination is offered in multiple languages or booklet layouts, translated options and answer-key positions can diverge. A reviewer may have to inspect many pairs manually, and a position-only key comparison can miss a meaning-preserving reorder. SameMark helps examination teams review four-option bilingual question pairs and inspect how a proposed meaning-based option mapping interacts with their answer keys.

**What does the project do?**

SameMark sends the two stems and eight answer choices to BharatGen Param 2 Embedding, ranks the 24 possible one-to-one choice mappings by cosine similarity, and replays the supplied keys against the proposed mapping. It shows the similarity matrix, plausible alternatives, simple review flags and potential credit differences. CSV imports can be audited sequentially as a paper, with item-level review links and a review-completeness report. A human reviewer confirms or leaves mappings unresolved; decisions and evidence can be exported. Its deterministic remedy simulator compares conditional scoring scenarios after explicit reviewer approval.

**Intended users**

Examination authorities, assessment and quality-assurance teams, bilingual subject-matter reviewers, translators and examination administrators.

**What is novel about it?**

The workflow connects cross-language option alignment to the concrete scoring consequence of an answer-key mapping, while keeping the key out of the model comparison and requiring human confirmation. The same interface exposes uncertainty and a reproducible scoring replay instead of presenting embedding similarity as proof. Saved-run revision comparison also shows which recorded review flags and conditional credit differences resolved, persisted or appeared after a revision; it is a reviewer aid, not certification.

**Future plans**

Build an independently reviewed multilingual benchmark; expand beyond four-option pairs; validate language-specific structural checks; measure latency and mapping/conflict metrics on real authorized Param 2 calls; and add a secure, deployed reviewer workspace only after privacy, access control and evaluation requirements are addressed.

**Languages tested**

English and Hindi appear in the authored smoke-test fixtures. The live Param 2 benchmark has not yet been run, so model performance in either language is **not yet measured**. No additional language is claimed as tested.

**Evaluation results**

Offline engineering suite: 28/28 tests passed using deterministic logic and synthetic vectors. Live Param 2 smoke run: 16/16 exact option mappings; 4/4 constructed stale-key conflicts detected; 0 false positives across 12 constructed controls. This is one run on four developer-authored English/Hindi base items repeated in four layouts; labels are constructed, cases are correlated and not independently adjudicated. Eleven of 16 cases still received a human-review or unresolved-wording status. It is smoke evidence, not a validated accuracy claim. Raw outputs and metrics are in `evaluation/live-results/2026-12-17/`.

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
