"""Run Param 2 against independently adjudicated bilingual mappings only.

No model-derived labels are accepted. The source labels must first be frozen in
adjudicated_labels.jsonl with agreement/adjudicated status.
"""
import json
import math
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, build_opener, ProxyHandler

ROOT = Path(__file__).resolve().parent
PREVIEW = ROOT / "annotation" / "review_batch_en_hi.jsonl"
GOLD = ROOT / "annotation" / "adjudicated_labels.jsonl"
BASE = "http://127.0.0.1:8775"
client = build_opener(ProxyHandler({}))


def request(path, body=None):
    payload = json.dumps(body, ensure_ascii=False).encode() if body is not None else None
    req = Request(BASE + path, data=payload, headers={"Content-Type": "application/json"})
    try:
        with client.open(req, timeout=65) as response:
            return json.load(response)
    except HTTPError as error:
        try:
            message = json.load(error).get("error", f"HTTP {error.code}")
        except Exception:
            message = f"HTTP {error.code}"
        raise RuntimeError(message) from None


def load_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def validate_gold(preview, labels):
    ids = {row["case_id"] for row in preview}
    by_id = {}
    for row in labels:
        cid = row.get("case_id")
        if cid not in ids or cid in by_id:
            raise ValueError("Gold labels contain an unknown or duplicate case ID")
        if row.get("adjudication_status") not in ("agreement", "adjudicated"):
            raise ValueError(f"Case {cid} is not independently adjudicated")
        mapping = row.get("gold_mapping")
        if mapping is not None and (not isinstance(mapping, list) or sorted(mapping) != [0, 1, 2, 3]):
            raise ValueError(f"Case {cid} has an invalid gold mapping")
        if row.get("stem_equivalent") not in ("yes", "no", "uncertain"):
            raise ValueError(f"Case {cid} has no stem-equivalence judgment")
        if not row.get("reviewer1_id") or not row.get("reviewer2_id"):
            raise ValueError(f"Case {cid} is missing independent reviewer IDs")
        if row["reviewer1_id"] == row["reviewer2_id"]:
            raise ValueError(f"Case {cid} must have two distinct reviewers")
        if row["adjudication_status"] == "agreement":
            if row.get("reviewer1_mapping") != row.get("reviewer2_mapping") or row.get("gold_mapping") != row.get("reviewer1_mapping"):
                raise ValueError(f"Case {cid} is marked agreement but reviewer labels differ")
            if row.get("reviewer1_stem_equivalent") != row.get("reviewer2_stem_equivalent") or row.get("stem_equivalent") != row.get("reviewer1_stem_equivalent"):
                raise ValueError(f"Case {cid} is marked agreement but stem labels differ")
        elif not str(row.get("adjudication_notes", "")).strip():
            raise ValueError(f"Case {cid} needs a recorded adjudication note")
        by_id[cid] = row
    if set(by_id) != ids:
        raise ValueError("Every preview case must have a frozen independent label before this pilot runs")
    return by_id


def wilson(successes, n, z=1.96):
    if not n:
        return None
    p = successes / n
    den = 1 + z * z / n
    center = (p + z * z / (2 * n)) / den
    half = z * math.sqrt((p * (1 - p) / n) + z * z / (4 * n * n)) / den
    return [max(0, center - half), min(1, center + half)]


def pair_metrics(rows):
    tp = fp = fn = 0
    for gold, predicted in rows:
        gs = {(i, j) for i, j in enumerate(gold)}
        ps = {(i, j) for i, j in enumerate(predicted)}
        tp += len(gs & ps)
        fp += len(ps - gs)
        fn += len(gs - ps)
    precision = tp / (tp + fp) if tp + fp else None
    recall = tp / (tp + fn) if tp + fn else None
    f1 = 2 * precision * recall / (precision + recall) if precision is not None and recall is not None and precision + recall else None
    return {"tp": tp, "fp": fp, "fn": fn, "precision": precision, "recall": recall, "f1": f1}


def run():
    if not GOLD.is_file():
        raise SystemExit("NOT RUN: create adjudicated_labels.jsonl only after two blind reviewers finish and resolve disagreements.")
    preview = load_jsonl(PREVIEW)
    gold = validate_gold(preview, load_jsonl(GOLD))
    status = request("/api/status")
    if not status.get("configured"):
        raise SystemExit("NOT RUN: connect and verify the Param 2 API in the local app first.")

    output_dir = ROOT / "human-pilot-runs" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    output_dir.mkdir(parents=True)
    outcomes = []
    for row in preview:
        q = {
            "id": row["case_id"], "lang_a": "English", "lang_b": "Hindi",
            "stem_a": row["stem_a"], "stem_b": row["stem_b"],
            "a": row["choices_a"], "b": row["choices_b"],
            "mode": "shared", "key_a": 0, "key_b": 0,
            "source": "BharatGen BhashaBench-Multi CC BY 4.0; blind human pilot",
            "stems_confirmed": True,
        }
        response = request("/api/analyse", {"question": q})
        result = response["result"]
        label = gold[row["case_id"]]
        predicted = result["best"]["mapping"]
        eligible = label["stem_equivalent"] == "yes" and label.get("gold_mapping") is not None
        outcomes.append({
            "case_id": row["case_id"], "base_item_id": row["base_item_id"],
            "gold_mapping": label.get("gold_mapping"), "predicted_mapping": predicted,
            "eligible_for_accuracy": eligible,
            "exact": predicted == label.get("gold_mapping") if eligible else None,
            "matrix": result["matrix"], "score_gap": result["gap"],
            "model": result["model_call"]["model"],
            "new_texts": result["model_call"]["new_texts"],
            "cached_texts": result["model_call"]["cached_texts"],
            "review_status": result["status"],
        })
        print(row["case_id"], "eligible" if eligible else "unscored", "exact" if outcomes[-1]["exact"] else "review", flush=True)

    scored = [r for r in outcomes if r["eligible_for_accuracy"]]
    correct = sum(r["exact"] for r in scored)
    pairs = [(r["gold_mapping"], r["predicted_mapping"]) for r in scored]
    report = {
        "status": "COMPLETED" if scored else "NO_SCORABLE_CASES",
        "dataset": "BharatGen BhashaBench-Multi CC BY 4.0; upstream automated translation disclosed",
        "language_pair": "English-Hindi",
        "independent_gold": "two reviewers; agreement/adjudication required by runner",
        "n_total": len(outcomes), "n_scored": len(scored), "n_unscored": len(outcomes) - len(scored),
        "exact_mapping": {"correct": correct, "n": len(scored), "accuracy": correct / len(scored) if scored else None, "wilson_95_ci": wilson(correct, len(scored))},
        "option_pair_metrics": pair_metrics(pairs),
        "limitations": ["20-item pilot only", "one English-Hindi dataset track", "upstream machine-translated source text", "not validation on official exam booklet translations", "human reviewers must be qualified and blinded"],
        "cases": outcomes,
    }
    (output_dir / "actual_outputs.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{correct}/{len(scored)} exact on adjudicated cases; output: {output_dir}", flush=True)


if __name__ == "__main__":
    run()
