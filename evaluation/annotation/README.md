# Independent bilingual annotation protocol

This template is empty by design. It contains no invented exam questions or gold labels. Use it only with questions the team is authorized to retain and review.

## Before annotation

1. Assign every source question a stable `base_item_id`; use a separate `case_id` and `variant_id` for each derived version. Keep all variants of a base item together in any train/calibration/test split.
2. Record source, retrieval date, rights basis, source locator and SHA-256 in the manifest. Do not add restricted exam content to the public repository.
3. Give at least two qualified bilingual reviewers the paired text without model output, answer keys or injected-fault labels. Use pseudonymous reviewer IDs.
4. Ask each reviewer to label option meaning correspondence independently. They may mark an option ambiguous/non-equivalent and may abstain. Do not force a one-to-one mapping if the item does not support one.

## Label format

- `choices_a_json`, `choices_b_json`: JSON arrays of exactly four strings, e.g. `["one","two","three","four"]`.
- `gold_mapping_json`: A-to-B zero-based mapping, e.g. `[1,0,2,3]`; use `null` for an ambiguous/non-bijective item. Never infer mapping from answer keys.
- `stem_equivalent`: `yes`, `no`, `uncertain`.
- `ambiguous`: `yes` or `no`.
- `critical_change_tags_json`: JSON array, e.g. `["negation","unit"]`.
- `key_a`, `key_b`: zero-based positions only after mapping is independently recorded; leave blank when unknown.
- `label_origin`: `independent_human`, `adjudicated_human`, or `deterministic_injection`.
- `review_count`, `adjudication_status`, `confidence`: document disagreements and resolutions; never silently replace an initial disagreement.

## Evaluation safeguards

- Freeze the split by `base_item_id` before tuning any threshold; store the test manifest hash.
- Separate injected transformation checks from claims about real translation quality. Synthetic variants validate handling of their declared transformation only.
- Report mapping accuracy, pair precision/recall/F1, conflict precision/recall/F1, false positives, abstention and reviewer disagreement with raw counts and language-pair sample sizes.
- Do not claim language-wise performance with too few independent base items. Do not treat correlated variants as independent samples.
- Publish only content allowed by the recorded rights basis. If items cannot be redistributed, publish hashes, locators and derived aggregate results instead.

The current repository has no independently adjudicated cases entered in this file. The live 16-case run remains a controlled smoke test.

## Interactive review and merge

Start SameMark and open `http://127.0.0.1:8775/review-preview`. Each reviewer should use a distinct pseudonym and a separate browser profile/session, review without seeing the other person's export, then download their JSON. A doctorate is not required: reviewers should be fluent in both languages; when a specialized term is outside their expertise, mark the mapping or stem uncertain and leave a note.

After both exports are available, merge them locally:

```sh
python3 evaluation/annotation/merge_reviews.py reviewer1.json reviewer2.json evaluation/annotation/adjudicated_labels.jsonl
```

The merge tool marks matching judgments as `agreement`; any disagreement remains `needs_adjudication` with no gold mapping. Resolve those cases with written notes before running `python3 evaluation/run_human_pilot.py`. The runner rejects incomplete, single-reviewer, non-adjudicated or inconsistent labels. Reviewer exports and finalized gold labels are git-ignored to protect personal notes and prevent accidental publication.
