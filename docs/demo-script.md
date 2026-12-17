# SameMark judge demo (about 3 minutes)

This walkthrough uses the app's existing illustrative practice question. It demonstrates workflow, not measured accuracy or a real examination incident. Connect Param 2 before the demo. Watch the on-screen cache/new-text counts and describe them accurately; a cached vector is a real earlier Param 2 output, but it is not a fresh API request during the demo.

## 0:00–0:40 — Start with the documented student impact

Start on the home screen's **Start here** panel. Say: “A reported Punjab teacher-eligibility exam dispute described the same answer at different option positions across English and Punjabi. The candidate received credit for the Punjabi response but still fell short of the qualifying score. SameMark is designed to help exam teams inspect this kind of alignment and scoring risk before relying on a paper.” Open **Explore the documented case** and select the scoring rule to show the conditional difference. This replay is a deterministic reconstruction of the case description; it does not run Param 2 or establish that SameMark would have prevented the dispute.

## 0:40–1:30 — Show how SameMark checks a practice pair

1. Return to Review workspace and choose **Try a practice example**.
2. State that the built-in English/Hindi item is synthetic and intentionally illustrates an option-order/key mismatch; it is not the court case.
3. Click **Compare with Param 2**. Point to the proposed mapping, cosine matrix and Parity Evidence Card. Explain that the model compares meanings while deterministic code enumerates mappings and replays the supplied keys.
4. Point out any uncertainty or review flags. Do not call a similarity value a probability or say that a translation is proven correct.

## 1:30–2:10 — Show human review and scoring evidence

1. Select a mapping after checking each bilingual option.
2. Enter a short reason identifying what was checked, then save the reviewer decision.
3. Open the deterministic replay/remedy simulator only as a conditional scenario. Explain that it does not decide the legally correct remedy or estimate candidate ranks.

## 2:10–2:40 — Show correction and regression

1. Use **Create a draft in matched order**, preserve the question ID, review the answer key and compare again.
2. Open Revision history and choose the earlier and revised runs, then compare them.
3. Explain which saved indicators resolved, persisted or appeared. The regression view compares stored evidence; it is not a certification that the revised item is correct.

## 2:40–3:00 — Close with evidence and limits

“The product uses BharatGen Param 2 Embedding as its only AI model. Our 16-case run is a small developer-authored English/Hindi pipeline smoke test, not an independently validated accuracy benchmark. The next validation step is bilingual human annotation of authorized source questions; SameMark does not yet claim validated multilingual accuracy.”

## Judge questions to prepare for

- **Does it solve all student language problems?** No. It focuses on bilingual four-option item alignment and conditional answer-key consequences for reviewer teams.
- **Can it certify a paper or prescribe a remedy?** No. It surfaces review evidence; human experts and exam authorities make those decisions.
- **How strong is the 16-case score?** Limited. Four authored base items are repeated under controlled layouts; labels are constructed and cases correlated.
- **What is the next evidence milestone?** Independently labeled, rights-cleared questions across named language pairs, with abstentions and disagreements retained.
