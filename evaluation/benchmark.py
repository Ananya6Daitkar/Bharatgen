"""Run the real application pipeline against controlled English/Hindi shuffles."""
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from engine import analyse

# Original practice data. Developer-authored pairs, not an independent test set.
ITEMS = [
    ("energy", ["Wind", "Sunlight", "Flowing water", "Coal"], ["हवा", "धूप", "बहता पानी", "कोयला"]),
    ("direction", ["North", "South", "East", "West"], ["उत्तर", "दक्षिण", "पूर्व", "पश्चिम"]),
    ("change", ["Increases", "Decreases", "Remains constant", "Cannot be determined"], ["बढ़ता है", "घटता है", "स्थिर रहता है", "निर्धारित नहीं किया जा सकता"]),
    ("time", ["Before sunrise", "At noon", "After sunset", "At midnight"], ["सूर्योदय से पहले", "दोपहर में", "सूर्यास्त के बाद", "आधी रात को"]),
]
VARIANTS = [("original", [0,1,2,3],0), ("stale", [1,0,2,3],0),
            ("rekeyed", [1,0,2,3],1), ("distractors", [0,2,1,3],0)]

def analyse_direct(q):
    from server import embeddings
    vectors, meta = embeddings(q["a"] + q["b"])
    return analyse(q, vectors), meta

def run(evaluate=analyse_direct, record=None):
    rows = []
    for name, left, right in ITEMS:
        for kind, order, key in VARIANTS:
            q = dict(id=name, stem_a="Choose a response", stem_b="एक उत्तर चुनें",
                     lang_a="English", lang_b="Hindi", a=left, b=[right[i] for i in order],
                     mode="separate" if kind=="rekeyed" else "shared", key_a=0, key_b=key,
                     stems_confirmed=True)
            out, meta = evaluate(q)
            gold = [order.index(i) for i in range(4)]
            rows.append(dict(item=name, variant=kind, gold=gold, predicted=out["best"]["mapping"],
                             exact=gold==out["best"]["mapping"], position_exact=gold==list(range(4)),
                             expected_conflict=gold[0]!=key, proposed_conflict=any(r["different"] for r in out["replay"]),
                             review_status=out["status"], model_call=meta))
            if record:
                record(rows[-1])
    return dict(base_items=len(ITEMS), variants=len(rows), exact=sum(r["exact"] for r in rows),
                position_exact=sum(r["position_exact"] for r in rows), results=rows)

if __name__ == "__main__":
    try:
        print(json.dumps(run(), ensure_ascii=False, indent=2))
    except ValueError as error:
        sys.exit(str(error))
