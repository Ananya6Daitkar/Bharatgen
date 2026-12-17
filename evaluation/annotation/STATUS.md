# Independent validation status

**Status: CANDIDATE REVIEW BATCH PREPARED; MODEL EVALUATION NOT RUN.** No independent bilingual labels are present.

A source register has been prepared from official material found during the follow-up. The State CET Cell's MHT-CET 2024 page is the most promising candidate pool because the official brochure documents English, Marathi and Urdu question-paper media, and the official site lists a question-paper/updated-key release. The source page does not itself establish that all paired papers are openly accessible or that question text can be redistributed; verify access and reuse rights before extracting or publishing any item. NTA notices and keys in the register provide context/reference only, not translation labels.

A 20-case candidate batch from the licensed BharatGen dataset is now prepared in `REVIEW_PREVIEW.md` and `review_batch_en_hi.jsonl`. It is explicitly a secondary pilot because the dataset card discloses upstream machine translation. Its answers and AI quality fields are excluded. Hindi options are deterministically shuffled; reviewers see no mapping, key, or Param 2 output.

No independent accuracy figure can be computed until two qualified bilingual reviewers independently label option correspondence and stem equivalence, without seeing model outputs or keys, and disagreements are adjudicated. Confirm that this disclosed, upstream-machine-translated BharatGen dataset is acceptable for a secondary pilot under the event rule before proceeding to Param 2 evaluation. For a primary claim about actual exam translation quality, replace or supplement it with rights-cleared official paired exam versions.

Use `gold_labels_template.csv` and the protocol in `README.md`. The target remains 300 base items, but the first milestone should be a modest, rights-cleared pilot (for example 20 items in one language pair); do not claim it is validated until review is actually complete. Any API evaluation must then use the frozen human labels and report failures, abstentions, language-pair sample sizes, and confidence intervals. The existing 16 authored variants remain a separate pipeline smoke test.

## Dataset search findings (17 Dec 2026)

The search screened the following candidates against SameMark's actual task: paired bilingual stems/options with a usable gold mapping, rights/provenance, and no prohibited model-generated translation labels.

- **INCLUDE** (Cohere Labs / EPFL; Apache-2.0 on the HF dataset card) is a strong multilingual *native-language exam QA* benchmark with English, Hindi and other languages, but it does not provide paired translations of the same four-option exam item. It can test single-language MCQ text handling; it cannot validate cross-language option correspondence. [Dataset](https://huggingface.co/datasets/CohereLabs/include-base-44), [paper](https://arxiv.org/abs/2411.19799).
- **BhashaBench-Multi** has CC BY 4.0 according to BharatGen's catalog. Its card documents automated translations and LLM quality scores. The preview uses neither those scores nor answer keys; the machine-translated origins are disclosed and human labels remain pending. Keep it a secondary pilot only unless the organizer confirms it is acceptable for evaluation. [BharatGen dataset catalog](https://bharatgen.com/datasets/), [dataset card](https://huggingface.co/datasets/bharatgenai/BhashaBench-Multi).
- **MedMCQA-Indic** is Apache-2.0 but its own card says the parallel Indic versions were translated using Claude Opus 5.5. It is excluded from this project's compliant primary evaluation. [Dataset card](https://huggingface.co/datasets/ekacare/MedMCQA-Indic).
- **INCLUDE**, **MHT-CET** and NTA sources can help identify native exam questions or official-language materials, but do not currently give this repository a rights-cleared, paired and independently human-adjudicated set ready for scoring. MHT-CET papers are exposed through an official student paper/key page; the public source found does not confirm redistribution rights or provide the pairs as a ready open dataset.
- Public parallel corpora such as IIT Bombay English-Hindi and Anuvaad are sentence/document translation resources, not exam MCQs with four aligned choices and do not supply SameMark gold labels.

**Search outcome:** no dataset was found that simultaneously meets all requirements for a primary independent SameMark benchmark. Do not relabel the existing 16 smoke variants or use Param 2 predictions as ground truth. The next action still needs a rights-cleared item source and two independent bilingual reviewers; the annotation template and source register are ready.

## Additional cross-check

The live Hugging Face cards were inspected on 17 Dec 2026. INCLUDE exposes language-specific MCQs and answer keys, not paired translations. BhashaBench-Multi exposes original and translated question/option columns and a CC BY 4.0 license, but its card exposes `llm_judge_scores`, back-translations and automatic translation metrics; that lineage makes it unsuitable for the requested primary evaluation. MedMCQA-Indic states its translations were generated using Claude Opus 5.5. These are useful research candidates only if the organizer explicitly accepts inherited AI-assisted data; they do not satisfy the strict independent set requested here.

The official MHT-CET 2024 student question-paper/key page was located, but it was not accessible through the research browser and its publication page does not establish an open redistribution license. Do not scrape or publish its question text on this basis alone. See the linked source register for its official brochure and the language policy.
