# Verified exam cases and SameMark impact roadmap

Research checked 17 December 2026. Historical incidents demonstrate a serious review need; they do not validate SameMark's detection accuracy or authorize the product to determine remedies.

## Documented cases

| Case | What the source establishes | Product lesson |
|---|---|---|
| NEET-UG 2018 Tamil | The Supreme Court reviewed translation complaints and set aside the Madras High Court's blanket 196-mark remedy. It discussed the need for better translation handling in future exams. [Supreme Court judgment](https://api.sci.gov.in/supremecourt/2018/25770/25770_2018_Judgement_22-Nov-2018.pdf) | Show conditional evidence and alternative score scenarios; do not declare a legally correct remedy. |
| NEET-UG 2018 Bengali | A Calcutta High Court order copy records five accepted translation errors among the candidate's claims and a candidate-specific 20-mark adjustment. [Order copy](https://lawsisto.com/uploads/documents/1546582126pdf_upload-355835.pdf); [SCC Times report](https://www.scconline.com/blog/post/2019/01/03/neet-ug-2018-candidate-awarded-compensatory-marks-in-lieu-of-error-in-translation-of-questions/) | Preserve a traceable path from question-level evidence to an explicitly reviewed scoring scenario. Do not generalize one court remedy. |
| MHT-CET 2025 | Maharashtra CET Cell published an additional examination notice after the original exam window. Press reporting identifies English translation and option-order problems; the official notice corroborates the re-exam. [Official CET Cell notices](https://cetcell.mahacet.org/page/21/?aid1=472189896160300); [Hindustan Times report](https://www.hindustantimes.com/cities/mumbai-news/cet-cell-admits-to-lapses-in-maths-exam-101746041235039.html) | Paper-level review and option alignment matter before publication; auditable issue summaries can help reviewers triage. |
| KPSC Gazetted Probationers 2024–25 | News reports describe translation objections and errors reported in both the original prelim and re-exam. The Karnataka Legislative Council question confirms the issue was raised, but is a question rather than an official finding. [Times of India](https://timesofindia.indiatimes.com/city/bengaluru/karnataka-public-service-commission-calls-for-objections-amidst-controversy-over-poor-translation-of-questions/articleshow/112902855.cms); [New Indian Express](https://www.newindianexpress.com/amp/story/states/karnataka/2025/Mar/13/karnataka-public-service-commission-exams-translators-to-face-action-for-errors-in-question-papers); [Legislative Council question](https://kla.kar.nic.in/council/sq06032025.pdf) | A corrected/reissued paper should be checked against its prior review record for unresolved and newly introduced indicators. |

## Implemented response: revision regression review

The Revision History page now compares two saved runs of the same question ID. It reports recorded review flags and conditional credit-difference pairs as resolved, persistent or new. It reuses stored outputs; it makes no model call and adds no AI model. The same question ID is required to reduce accidental comparisons between unrelated items.

This is a reviewer aid, not a safety gate. The current format does not maintain stable identifiers for each answer choice across edits; comparing choice positions is only meaningful when the reviewer preserves option order. A future version should support explicit revision lineage, stable choice IDs, reviewer-confirmed correspondence, and paper-level regression reports. Do not describe the present feature as proof that a correction is right or that a whole exam is ready.

## Ranked implementation opportunities

1. **Revision regression review (implemented):** catches persisted/new indicators after paper edits with no additional model call. Demonstration: show a warning disappear and a different one persist or appear in a saved revision.
2. **Pre-publication bilingual review completeness:** extend the current CSV audit to collect reviewer disposition and evidence for every flagged item and make omissions obvious. It should report completion only, never “fairness certified.”
3. **Evidence-linked historical case replay:** add a small set of sourced case summaries and synthetic, clearly labeled examples, without republishing protected exam questions or implying the cases are benchmark labels.
4. **Complaint clustering:** defer until a lawful, consented, privacy-protected and independently reviewed complaint dataset exists; otherwise the feature risks exposing students and amplifying mistaken allegations.
5. **Candidate-level score/rank impact:** defer until an authorized anonymized response dataset and scoring rules exist. Never infer cohort impact from one question's four options.

## Evidence and limits

These cases establish real-world consequences, not SameMark performance. The existing live 16-case run remains a controlled English/Hindi pipeline smoke test, not independently validated multilingual accuracy. The 300-case benchmark is still pending. Param 2 Embedding remains the sole model integration; deterministic code performs alignment scoring, checks and replay. Sources above were checked during this research; reported details are distinguished from official notices and judgments.
