"""Metrics calculated only from recorded model outputs; no inferred successes."""
def metrics(rows):
    groups={}
    for r in rows:
        for key in ('all','language:English-Hindi','variant:'+r['variant']):
            groups.setdefault(key,[]).append(r)
    report={}
    for key, rs in groups.items():
        tp=sum(r['expected_conflict'] and r['proposed_conflict'] for r in rs)
        fp=sum(not r['expected_conflict'] and r['proposed_conflict'] for r in rs)
        fn=sum(r['expected_conflict'] and not r['proposed_conflict'] for r in rs)
        tn=len(rs)-tp-fp-fn
        report[key]={'n':len(rs),'tasks':{'exact_mapping':{'embedding_assignment':sum(r['exact'] for r in rs)/len(rs),'position_baseline':sum(r['position_exact'] for r in rs)/len(rs)},'proposed_conflict':{'tp':tp,'fp':fp,'fn':fn,'tn':tn,'precision':tp/(tp+fp) if tp+fp else None,'recall':tp/(tp+fn) if tp+fn else None,'false_positive_rate':fp/(fp+tn) if fp+tn else None}}}
    return report

if __name__ == '__main__':
    import json
    import sys
    from pathlib import Path
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python3 evaluation/metrics.py evaluation/run-*/cases.jsonl')
    source = Path(sys.argv[1])
    rows = [json.loads(line) for line in source.read_text().splitlines() if line.strip()]
    if not rows:
        raise SystemExit('No completed cases found; no metrics written.')
    report = metrics(rows)
    destination = source.parent / 'metrics.json'
    destination.write_text(json.dumps(report, indent=2))
    print(f'{len(rows)} recorded cases; metrics written to {destination}')
