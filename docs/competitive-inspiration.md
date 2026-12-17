# SameMark: winner patterns and next USP

Research checked on 17 December 2026. A Devpost award badge verifies that a project received the award shown on its page; it does not reveal judges' scores or prove which individual product choices caused the win. Treat these as design references, not a recipe or guarantee.

## What to learn from relevant projects

| Project | Verified award / relevance | Transferable design lesson | SameMark boundary |
|---|---|---|---|
| [Dasko](https://devpost.com/software/dasko-gxvzie) | GenAI Zürich Hackathon 2026, “GenAI Hack Winner”; tests teaching material through several simulated learner responses. | Look for disagreement among different answer interpretations instead of trusting one overall quality score. | Do not add its multiple LLM student agents. The Embeddathon permits Param 2 Embedding only. Use independently authored and bilingual-reviewer-labeled cases to test ambiguity. |
| [Conduit](https://devpost.com/software/conduit-sbq7go) | TritonHacks 26, “Winner First Prize”; describes ambiguity in lip-reading and presents several candidate readings. | When evidence is ambiguous, show alternatives and let the person decide; do not force a single answer. | SameMark already computes alternative option mappings and unresolved states. Make those states central to the demo; keep reviewer approval explicit. |
| [Transcribify](https://devpost.com/software/transcribify-xli0no) | ConHacks 2023, “Winner Third Prize”; story begins with a classmate's language-access difficulty. | Start the pitch with a concrete learner problem and show a working path from that problem to a useful outcome. | Inspiration is user-centered storytelling only. Do not copy its Google/OpenAI stack or translation/transcription features. |
| [EmoLens](https://devpost.com/software/emolens) | IncludAI, “Winner Grand Prize”; centers user interpretation and accessibility controls. | Keep the affected person in control, provide accessible presentation, and make the tool's uncertainty understandable. | SameMark's reviewer is the final authority. Do not import its model stack or make clinical-style inferences. |

Adjacent project: [Exam Proof](https://devpost.com/software/exam-proof) describes simulated students for quiz ambiguity and answer leakage, but its Devpost page does not show a prize. It is useful as a competitor reference, not a verified winner. SameMark should distinguish itself through cross-language answer-key alignment and scoring parity rather than generic quiz review.

## Highest-priority SameMark USP to build next

### Paper-level multilingual scoring-parity gate

SameMark now runs imported question pairs sequentially, summarizes issue states, links to each item for review, exports the paper audit and shows whether each item has a resolved reviewer decision. The gate is a review-completeness check, not an automatic fairness verdict.

The paper-level gate now implements:

1. Run every imported question pair and show overall counts for likely mapping changes, potential key/credit differences, weak matches and unresolved items.
2. Open each issue with its two language versions, proposed option mapping, actual answer keys, score consequence, similarity evidence and reason for the review flag.
3. Require a reasoned human decision for each review-required item before a **review-completeness** summary can pass. Do not label that summary a fairness certification or academic approval.
4. Export the complete paper-level evidence and decisions as one audit package.

This sharpens SameMark's distinct product claim: **find where changing language or option order could change how an answer key awards marks, then give reviewers the evidence to resolve it.** It extends the current matching and remedy workflow rather than adding an unrelated model-powered feature.

## Evidence work to do alongside it

The live run currently has 16/16 exact mappings, but only four authored English/Hindi base questions repeated across layouts, and 11/16 variants still carry a human-review or unresolved-wording status. Before tuning thresholds or claiming language performance, create a larger set of distinct question pairs and have bilingual subject reviewers label equivalence, answer-key mapping and critical changes independently. Keep disagreements and abstentions in the report.

## Defer for this submission

- Collective objection clustering: needs real, consented multilingual grievances and reviewer-validated clusters.
- Historical error memory: needs sourced, verified records and provenance.
- Candidate-population/rank-impact digital twin: needs justified response distributions and scoring assumptions; synthetic candidate data should not look like observed impact.

These features may fit a later roadmap. Under the current deadline, they add more validation burden than judging value.

## Event fit

The [official Embeddathon page](https://bharatgen.com/events/embeddathon/) says products are judged on usefulness, end-to-end function, result quality and explanation, and restricts products to Param 2 Embedding as their only AI model. The recommended gate is therefore a focused deterministic workflow around Param 2 proposals, not a new model-powered persona or complaint agent.
