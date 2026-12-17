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
| Independent evaluation dataset / languages | FAIL | A 20-item English–Hindi blind-review candidate batch is prepared, but it is upstream machine-translated and no independent labels are frozen. The four-item live smoke fixture does not establish accuracy. |
| Major local workflows | PASS | UI provides comparison, parity evidence with alternative mappings and conditional score impacts, CSV paper audit with evidence-rich export, item review links, completeness report/export, history, replay, remedy simulation, and the blind-review preview. Backend tests and JavaScript syntax checks pass; visual browser click-through is not claimed here. |
| Judge-ready end-to-end walkthrough | PASS | A timed script is available in `docs/demo-script.md`; it explicitly distinguishes synthetic illustration, cached/fresh API use, reviewer action, revision comparison and measured-evidence limits. |
| Independent multilingual ground truth | FAIL | Two separate reviewer exports, agreement merge, adjudication checks and a checkpointed Param 2 runner are implemented. The actual human reviews and rights-cleared primary paired exam items are still missing. |
| Public live demo | PENDING | No production deployment was configured or verified. A local development server is not a public demo. Deploy only with server-side secrets and then verify workflows. |
| Presentation link | PENDING | No current verified submission-ready presentation URL. Do not use the prior draft deck as measured-results evidence. |
| Devpost inspiration | PASS | README links researched Devpost inspiration; `docs/competitive-inspiration.md` names verified winners, distinguishes adjacent Exam Proof without a shown award, and records which design lessons can be adapted within Param 2-only rules. |
| Team name and certificate names | PENDING | Supply team name and each member's full legal/certificate name exactly as required. |
| Submission form answers | PASS | Ready-to-copy draft in `SUBMISSION_FORM_ANSWERS.md`; flagged unknowns remain visibly pending. |
| Event API key form field | PENDING | Enter the event-issued key only in the official submission form or local app as appropriate. Never add it to GitHub or this checklist. |
| Official submission itself | PENDING | Team lead must complete the official event form, declarations, participant details and any required demo/presentation fields. |

## Manual inputs still needed

1. Recruit a second fluent English–Hindi reviewer. Each reviewer should independently finish the 20-item preview in a separate browser profile and export their labels; resolve disagreements with notes. Specialized items can be marked uncertain. A doctorate is not required.
2. Obtain organizer confirmation that the disclosed upstream-machine-translated candidate batch is acceptable for a secondary pilot, or substitute rights-cleared official paired papers for a primary claim.
3. After the labels are frozen, run `python3 evaluation/run_human_pilot.py` against the connected local Param 2 app and include only the generated results; do not turn this candidate batch into a primary exam-accuracy claim.
4. Provide exact team name, certificate names, lead contact details, team background, attendance mode and age/declaration details required by the official form.
5. Add a verified live-demo URL and presentation URL if available, then recheck the official form and submit. This repository push does not submit the entry.

## Reproduction

```sh
cd samemark
python3 -m unittest discover -s tests -v
python3 evaluation/metrics.py evaluation/run-*/cases.jsonl
```

The metrics command requires a completed live run. No accuracy score should be entered until one exists.
