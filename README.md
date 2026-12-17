# SameMark

**Same meaning. Same mark?** SameMark is a local-first bilingual examination review tool for comparing answer choices across two language versions, checking how a reviewer-approved mapping interacts with answer keys, and recording a traceable human decision.

It is built for examination authorities, assessment teams, bilingual subject-matter reviewers and translators. A Param 2 embedding proposes choice alignments; it does not certify translation quality, solve questions or decide whether a scoring remedy is legally correct.

## What works today

- Compare four answer choices in two language versions using BharatGen Param 2 Embedding.
- Compare **3–23 versions** in the Version Mesh: Param 2 proposes every pairwise option mapping, deterministic code checks whether those mappings compose around language triangles, and (optionally) checks whether the answer keys point to the same proposed option identity. A cycle mismatch localizes disagreement for review; it does not identify the faulty translation.
- Start with a judge-facing problem story and documented Punjab exam dispute, then follow a three-step path: model-proposed alignment, bilingual human review, and conditional scoring replay. The linked court-case replay is a deterministic reconstruction; the built-in comparison item is a separate synthetic practice example.
- Inspect all 16 cross-language cosine scores and the 24 possible one-to-one mappings.
- Replay the configured answer keys against the proposed mapping and highlight pairs with different credit.
- Show a **Parity Evidence Card** with the best mapping, every near-best alternative, conditional credit differences, and the key-blind boundary. Competing mappings that disagree on credit are marked for priority review; similarity remains uncalibrated evidence, never a fairness verdict.
- Flag duplicate choices, selected negation/qualifier terms, differing stem numbers, option-to-stem literal overlap and low/ambiguous similarity for human review.
- Keep run history and reviewer decisions locally; export JSON/CSV audit records.
- Compare two saved runs for the same question ID and inspect which review flags and conditional credit differences resolved, persisted or appeared. This regression check reuses stored results and requires reviewer interpretation; option-position comparisons assume the order is preserved.
- Import up to 200 paired questions from CSV and run a sequential paper-level audit with an issue summary, per-item review links, completeness status and JSON export.
- Try a deterministic scoring replay and a reviewer-approved remedy counterfactual without an API call.

### USP implementation status

| Proposed USP | Current implementation | Status |
|---|---|---|
| Examination crash testing | One paired question at a time; duplicate, selected negation/qualifier, numeric-stem and literal-overlap review flags. No full multi-paper publication gate. | Partial |
| Answer leakage review | Literal option/stem overlap and uncalibrated stem/option cosine evidence; indicators require human review and do not establish leakage. | Partial |
| Digital examination twin | No candidate-level or population score/rank simulation. | Not implemented |
| Fairness remedy simulator | Four-choice, one-question counterfactuals for current keys, re-key, exclusion and universal credit; requires an approved mapping. No candidate-level outcomes or negative-marking scheme. | Partial |
| Collective objection intelligence | No complaint intake, cross-language clustering or objection drafting. | Not implemented |
| Examination error memory | No historical issue database or retrieval. | Not implemented |

### Deliberate limits

The single-question form accepts one pair at a time. CSV paper audits run imported pairs sequentially (up to 200) and preserve each result in history. The tool does not support PDF/image ingestion or OCR, translation, question solving, candidate-rank impact estimates, student objection collection, a verified incident database or an automatic publication decision. Negation/number/unit/literal checks have limited language coverage. The similarity thresholds are provisional and uncalibrated. Every proposed match and remedy requires human review.

## Run locally

Requires Python 3.9+; no third-party Python packages or build step.

```sh
python3 server.py
```

Open [http://127.0.0.1:8775](http://127.0.0.1:8775), choose **Model connection**, and enter the event-issued API key. The key is held in the running server process memory and cleared when the process exits. Connecting performs one real embedding request with a fixed connection-check sentence; the UI reports connected only after that request succeeds. Do not paste the key into a public issue, source file, screenshot or this chat. The app uses the fixed BharatGen Param 2 endpoint and model shown on the connection page. The interface labels the app as a local workspace; do not expose this development server to the public internet.

Alternatively, copy `.env.example` to `.env`, set local values, and restart. `.env` and the SQLite database are git-ignored. Never commit them. If the endpoint/request contract supplied by the event changes, update the adapter only after checking the event documentation.

## Architecture and model use

```text
Browser (web/) → local Python HTTP server (server.py)
                         ├── BharatGen Param 2 Embedding HTTPS API
                         ├── engine.py: cosine scores, 24-permutation search, flags, key replay
                         └── SQLite: local runs, reviews and hashed-text vector cache
```

There is exactly one model integration in the product: an HTTPS `POST` to `https://api-3cf4b59f.bharatgen.com/v1/embeddings`, with model `param2-embedding`, bearer authorization and a list of input strings. Connecting first sends one fixed connection-check sentence. For a fresh normal comparison it sends eight answer-option strings and the two question stems (10 texts total); repeated texts may be served from the local cache. A Version Mesh run sends four options plus one stem for each supplied version (5 × number of versions), embedding each distinct text once before deterministic pairwise matching. The benchmark sends the eight option strings per case. No answer-key position or reviewer decision is sent to the embedding API. Redirects are rejected so the bearer token cannot be forwarded to another host. TLS certificate checks stay enabled; when Python has no configured CA bundle, the adapter uses the available operating-system CA file. Response indices, vector dimensions, finite values and nonzero norms are checked before saving vectors. Call metadata separates newly embedded, previously cached, and duplicate-in-request text counts.

The engine is deterministic Python: it normalizes vectors, calculates cosine similarity, scores all 24 one-to-one mappings, applies simple text/number checks and replays the answer keys. It does not call another AI model, translator, reranker or generative API. Param 2 is used for the core cross-language choice-alignment proposal. Similarity is not a probability or proof of equivalence. Current `.55` minimum and `.03` alternative margin are not calibrated.

## Evaluation

See [SameMarkBench status and data acquisition plan](evaluation/SAMEMARKBENCH_PLAN.md). **The requested 300 independently validated multilingual base items are not currently available.** A 20-item English–Hindi candidate review batch was prepared from CC BY BharatGen BhashaBench-Multi. Its card documents upstream automated translation and model-based quality evaluation, so it is disclosed as a secondary review pilot, not independent primary ground truth. No Param 2 evaluation has been run on this batch and no language-wise accuracy results are claimed.


The repository has **35 offline automated tests** for deterministic scoring, ambiguity, malformed vectors, review indicators, benchmark bookkeeping, remedy arithmetic, saved-run revision comparison, two-reviewer label merging, and multilingual mesh/cycle behavior. Mesh tests use synthetic vectors and do **not** measure Param 2 accuracy. One live synthetic English/Hindi/Bengali Version Mesh API smoke check produced three pairwise mappings and flagged one ambiguous edge; it is not an accuracy result. See [`SAMEMARK_EVALUATION_REPORT.md`](SAMEMARK_EVALUATION_REPORT.md) and [`evaluation/live-results/2026-12-17/version-mesh-live.json`](evaluation/live-results/2026-12-17/version-mesh-live.json).

See [`docs/demo-script.md`](docs/demo-script.md) for a timed judge walkthrough and [`evaluation/annotation/`](evaluation/annotation/) for the independent annotation protocol, source register and [20-case blind English–Hindi review preview](evaluation/annotation/REVIEW_PREVIEW.md). The preview uses CC BY BharatGen BhashaBench-Multi text, whose card discloses upstream automated translations; keys and upstream AI quality scores are withheld. It is a candidate secondary pilot, not independent gold ground truth. No Param 2 run or accuracy score exists for it until human labels are independently reviewed and frozen. The interactive reviewer is available at `http://127.0.0.1:8775/review-preview`; it saves drafts locally and exports reviewer JSON. Each reviewer must work independently and export separately. The review template, [merge procedure](evaluation/annotation/README.md), and evidence-rich CSV export are ready. Version Mesh returns a downloadable JSON audit with pairwise score matrices, option mappings, alternatives, cycle witnesses, key-lineage assumptions, and model-call counts. After two blind reviews and adjudication, run `python3 evaluation/run_human_pilot.py` with the connected local Param 2 app. Runs checkpoint completed cases and stay git-ignored.

The live smoke benchmark contains 16 controlled variants from four developer-authored English/Hindi option sets (original order, stale-key shuffle, rekeyed shuffle and distractor shuffle). The cases are related variants, not 16 independent examination items. The expected mapping/conflict labels are constructed from the fixture. It is a pipeline smoke test, not an independently labeled benchmark or evidence of multilingual superiority.

**Latest live API smoke run: 16/16 exact mappings; 4/4 controlled stale-key conflicts flagged; 0 false positives across 12 constructed controls.** The fresh 17 December run is recorded in [`evaluation/live-results/2026-12-17-connected-rerun/`](evaluation/live-results/2026-12-17-connected-rerun/). It uses four developer-authored English/Hindi base items repeated across four layouts; labels are constructed, cases are correlated, and the set is not independently reviewed. Eleven of 16 cases still received a human-review or unresolved-wording status, in addition to other review flags. This is pipeline evidence, not validated accuracy or a generalization claim. See [prior raw outputs and limitations](evaluation/live-results/2026-12-17/README.md). After entering the API key in the local app, reproduce it with:

```sh
python3 evaluation/live.py
# If the connected local app uses another port:
SAMEMARK_BASE_URL=http://127.0.0.1:8776 python3 evaluation/live.py
```

The runner waits for the local app to report a configured key, records each result under a timestamped `evaluation/run-*` directory and prints exact mapping failures. It stops on API error and records an error file; treat an incomplete run as incomplete, not as a score. Report metrics can be regenerated with:

```sh
python3 evaluation/metrics.py evaluation/run-*/cases.jsonl
```

The scripts do not fabricate success on errors. Review [evaluation/REPORT.md](evaluation/REPORT.md) for the current evidence status and interpretation limits.

## Checks

```sh
python3 -m unittest discover -s tests -v
node --check web/app.js
node --check web/lab.js
```

## Repository structure

- `server.py` — local HTTP routes, fixed Param 2 adapter and persistence.
- `engine.py` — deterministic pairwise assignment, mesh-cycle checks, validation, flags and credit replay.
- `lab.py` — explicit-approval deterministic remedy scenarios.
- `web/` — existing product interface, replay and client code.
- `evaluation/` — fixtures, live runner, metrics and evidence report.
- `tests/` — offline deterministic tests.
- `docs/lab.md` — remedy simulator assumptions.

## Inspiration and provenance

The product is motivated by the public record of multilingual examination disputes, including the NEET-UG 2018 Tamil translation case. The Supreme Court set aside the Madras High Court's across-the-board 196-mark remedy; SameMark therefore presents remedy arithmetic as conditional scenarios and never labels one outcome legally correct. See the [Supreme Court judgment](https://api.sci.gov.in/supremecourt/2018/25770/25770_2018_Judgement_22-Nov-2018.pdf).

Further sourced cases and the impact roadmap—including NEET-UG Bengali, MHT-CET and KPSC—are documented in [verified exam cases and roadmap](docs/verified-exam-cases-and-roadmap.md). These incidents motivate the workflow; they do not validate SameMark's accuracy.

For researched Devpost winner patterns and the next recommended USP, see [competitive inspiration](docs/competitive-inspiration.md). The credits cover Transcribify, Dasko, Conduit and EmoLens, and distinguish them from adjacent non-winner Exam Proof. SameMark borrows user-centered storytelling, visible uncertainty and human control—not their model stacks.

## Submission

See [SUBMISSION_CHECKLIST.md](SUBMISSION_CHECKLIST.md) and [SUBMISSION_FORM_ANSWERS.md](SUBMISSION_FORM_ANSWERS.md). They distinguish verified items from details the team still needs to provide. The project is a prototype; no first-prize or deployment claim is made.
