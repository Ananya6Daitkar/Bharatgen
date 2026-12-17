# SameMark judge demo (about 4 minutes)

This walkthrough starts with a documented case reconstruction, then demonstrates Version Mesh on a synthetic three-language item. It does not use the court question as benchmark data. Connect Param 2 before the demo. Watch the on-screen cache/new-text counts and describe them accurately; a cached vector is a real earlier Param 2 output, but it is not a fresh API request during the demo.

## 0:00–0:40 — Start with the documented student impact

Start on the home screen's **Start here** panel. Say: “A reported Punjab teacher-eligibility exam dispute described the same answer at different option positions across English and Punjabi. The candidate received credit for the Punjabi response but still fell short of the qualifying score. SameMark is designed to help exam teams inspect this kind of alignment and scoring risk before relying on a paper.” Open **Explore the documented case** and select the scoring rule to show the conditional difference. This replay is a deterministic reconstruction of the case description; it does not run Param 2 or establish that SameMark would have prevented the dispute.

## 0:40–2:30 — Show the Version Mesh mechanism

1. Open **Version Mesh** and click **Load synthetic 3-language example**. Say explicitly that it is synthetic and only checks the workflow.
2. Click **Run version mesh with Param 2**. Show each pairwise one-to-one assignment, alternative count, weakest option link, and stem score.
3. Trace one option through English → Hindi → Bengali and compare that composed path with the direct English → Bengali edge. Show the optional answer-key lineage result.
4. Explain that a cycle mismatch identifies conflicting model proposals, not the incorrect translation. A clean graph is not proof of equivalence. Do not call cosine a probability.
5. Download the JSON audit and point out its model call counts and assumptions.

## 2:30–3:10 — Show the detailed pairwise reviewer flow

1. Return to Review workspace and choose **Try a practice example**.
2. State that the English/Hindi practice item is synthetic and separate from the court case.
3. Click **Compare with Param 2**. Point to the proposed mapping, cosine matrix, uncertainty, and Parity Evidence Card.
4. Select a mapping after checking each bilingual option.
5. Enter a short reason identifying what was checked, then save the reviewer decision.

## 3:10–3:35 — Show correction and regression

1. Use **Create a draft in matched order**, preserve the question ID, review the answer key and compare again.
2. Open Revision history and choose the earlier and revised runs, then compare them.
3. Explain which saved indicators resolved, persisted or appeared. The regression view compares stored evidence; it is not a certification that the revised item is correct.

## 3:35–4:00 — Close with evidence and limits

“The product uses BharatGen Param 2 Embedding as its only AI model. Our 16-case run is a small developer-authored English/Hindi pipeline smoke test, not an independently validated accuracy benchmark. The next validation step is bilingual human annotation of authorized source questions; SameMark does not yet claim validated multilingual accuracy.”

## Judge questions to prepare for

- **Does it solve all student language problems?** No. It focuses on four-option cross-language version consistency and conditional answer-key lineage for reviewer teams.
- **Can it certify a paper or prescribe a remedy?** No. It surfaces review evidence; human experts and exam authorities make those decisions.
- **How strong is the 16-case score?** Limited. Four authored base items are repeated under controlled layouts; labels are constructed and cases correlated.
- **What is the next evidence milestone?** A fresh Param 2 mesh run, then independently labeled, rights-cleared items across three or more language editions, with abstentions and disagreements retained.
