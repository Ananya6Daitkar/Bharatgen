"""Merge two blind-review exports into a gold-label draft; no model calls."""
import json
import sys
from pathlib import Path


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def norm_mapping(value):
    if not isinstance(value, list) or len(value) != 4:
        raise ValueError("Each reviewer must label all four English options or mark them uncertain.")
    if any(x == "uncertain" or x == "" for x in value):
        return None
    if any(x not in ("A", "B", "C", "D") for x in value) or len(set(value)) != 4:
        raise ValueError("A reviewer mapping must be a one-to-one A–D match; mark uncertain rather than forcing a match.")
    return ["ABCD".index(x) for x in value]


def merge(first, second):
    p1, p2 = read(first), read(second)
    r1, r2 = p1.get("reviewer", {}), p2.get("reviewer", {})
    id1, id2 = r1.get("id"), r2.get("id")
    if not id1 or not id2 or id1 == id2:
        raise ValueError("Provide two distinct reviewer pseudonyms.")
    accepted_fluency = {"Fluent in both", "Professional bilingual reviewer"}
    if r1.get("fluency") not in accepted_fluency or r2.get("fluency") not in accepted_fluency:
        raise ValueError("Both reviewers must confirm English and Hindi fluency before labels can be used as gold.")
    c1 = {x["case_id"]: x for x in p1.get("cases", [])}
    c2 = {x["case_id"]: x for x in p2.get("cases", [])}
    if not c1 or set(c1) != set(c2):
        raise ValueError("Both reviewer exports must contain the same complete case set.")
    output = []
    for cid in sorted(c1):
        a, b = c1[cid], c2[cid]
        m1, m2 = norm_mapping(a.get("mapping")), norm_mapping(b.get("mapping"))
        s1, s2 = a.get("stem_equivalent"), b.get("stem_equivalent")
        u1, u2 = a.get("ambiguous"), b.get("ambiguous")
        if s1 not in ("yes", "no", "uncertain") or s2 not in ("yes", "no", "uncertain"):
            raise ValueError(f"{cid}: both reviewers must label stem equivalence.")
        if u1 not in ("yes", "no", "uncertain") or u2 not in ("yes", "no", "uncertain"):
            raise ValueError(f"{cid}: both reviewers must label ambiguity.")
        if not a.get("confidence") or not b.get("confidence"):
            raise ValueError(f"{cid}: both reviewers must select confidence.")
        agreement = m1 == m2 and s1 == s2 and u1 == u2
        if agreement:
            gold_mapping, stem, ambiguous = m1, s1, u1
            status, notes = "agreement", ""
        else:
            gold_mapping, stem, ambiguous = None, "uncertain", "uncertain"
            status = "needs_adjudication"
            notes = "Reviewer labels differ; adjudicate only after both blind exports are frozen."
        output.append({
            "case_id": cid, "reviewer1_id": id1, "reviewer2_id": id2,
            "reviewer1_mapping": m1, "reviewer2_mapping": m2,
            "reviewer1_stem_equivalent": s1, "reviewer2_stem_equivalent": s2,
            "reviewer1_ambiguous": u1, "reviewer2_ambiguous": u2,
            "reviewer1_confidence": int(a["confidence"]), "reviewer2_confidence": int(b["confidence"]),
            "reviewer1_notes": a.get("notes", ""), "reviewer2_notes": b.get("notes", ""),
            "gold_mapping": gold_mapping, "stem_equivalent": stem, "ambiguous": ambiguous,
            "adjudication_status": status, "adjudication_notes": notes,
        })
    return output


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit("Usage: python3 evaluation/annotation/merge_reviews.py reviewer1.json reviewer2.json output.jsonl")
    try:
        merged = merge(sys.argv[1], sys.argv[2])
        Path(sys.argv[3]).write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in merged), encoding="utf-8")
        pending = sum(x["adjudication_status"] != "agreement" for x in merged)
        print(f"Wrote {len(merged)} labels; {pending} need adjudication. Param 2 runner will reject pending rows.")
    except (ValueError, KeyError, TypeError) as error:
        raise SystemExit(str(error))
