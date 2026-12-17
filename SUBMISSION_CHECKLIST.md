# SameMark submission checklist

Status reflects the local project audit on 17 December 2026. **PASS** means verified here; **FAIL** means a known requirement is unmet; **PENDING** means it needs live evidence or team input.

| Requirement | Status | Evidence / action |
|---|---|---|
| Public GitHub repository | PASS | Pushed and verified public at `https://github.com/Ananya6Daitkar/Bharatgen` (branch `main`, latest commit verified after push). |
| Organized, functional source | PASS | Python standard-library server, browser client, evaluation scripts, docs and tests are packaged. Offline tests are run for the latest commit before submission. |
| README overview and use case | PASS | README covers problem, users, setup, architecture, limitations and product flow. |
| Every model call and sole-model compliance | PASS | Audited the app source: one fixed BharatGen Param 2 embeddings endpoint/model; no alternate AI provider or fallback. The code uses deterministic Python for scoring and checks. |
| Secret handling | PASS | Key entered in local UI and held in process memory; `.env`, SQLite and Python caches are ignored. No key is committed. |
| Evaluation queries and expected/product outputs | PASS | The 16-case controlled fixture and live runner are included. |
| Actual Param 2 outputs / accuracy | PASS | A complete live run recorded 16/16 exact mappings and 4/4 constructed conflicts with 0/12 control false positives. Raw outputs/metrics are committed in `evaluation/live-results/2026-12-17/`. This is a tiny smoke fixture, not independently validated accuracy. |
| USP scope | FAIL | Core bilingual review and one-question remedy simulation work; the digital twin, cohort scoring, collective objection intelligence and verified error memory are not implemented. Leakage/crash indicators are partial and uncalibrated. |
| Independent evaluation dataset / languages | FAIL | Current live smoke fixture has four developer-authored English/Hindi base items; it is not independently labeled and does not establish accuracy. Add reviewed items and any claimed language coverage. |
| Major local workflows | PASS | UI provides comparison, a parity evidence card with alternative mapping/scoring outcomes, CSV paper audit, item review links, completeness report/export, history, replay and remedy simulation. Backend tests and JavaScript syntax checks pass; visual browser click-through is not claimed here. |
| Judge-ready end-to-end walkthrough | PASS | A timed script is available in `docs/demo-script.md`; it explicitly distinguishes synthetic illustration, cached/fresh API use, reviewer action, revision comparison and measured-evidence limits. |
| Independent multilingual ground truth | FAIL | The 16 live cases are constructed smoke variants, not independently labeled evidence. A reviewer template, protocol and official source register are in `evaluation/annotation/`; paired item access/rights checks and qualified reviewers are still needed. |
| Public live demo | PENDING | No production deployment was configured or verified. A local development server is not a public demo. Deploy only with server-side secrets and then verify workflows. |
| Presentation link | PENDING | No current verified submission-ready presentation URL. Do not use the prior draft deck as measured-results evidence. |
| Devpost inspiration | PASS | README links researched Devpost inspiration; `docs/competitive-inspiration.md` names verified winners, distinguishes adjacent Exam Proof without a shown award, and records which design lessons can be adapted within Param 2-only rules. |
| Team name and certificate names | PENDING | Supply team name and each member's full legal/certificate name exactly as required. |
| Submission form answers | PASS | Ready-to-copy draft in `SUBMISSION_FORM_ANSWERS.md`; flagged unknowns remain visibly pending. |
| Event API key form field | PENDING | Enter the event-issued key only in the official submission form or local app as appropriate. Never add it to GitHub or this checklist. |
| Official submission itself | PENDING | Team lead must complete the official event form, declarations, participant details and any required demo/presentation fields. |

## Manual inputs still needed

1. Enter the event API key in the local app and complete the 16-case live run; preserve every case and error.
2. Provide exact team name, certificate names, lead contact details, team background, attendance mode and age/declaration details required by the official form.
3. Add a verified live-demo URL and presentation URL if available.
4. Recheck the official submission page and submit before the event deadline. This repository push does not submit the entry.

## Reproduction

```sh
cd samemark
python3 -m unittest discover -s tests -v
python3 evaluation/metrics.py evaluation/run-*/cases.jsonl
```

The metrics command requires a completed live run. No accuracy score should be entered until one exists.
