import json,time
from collections import Counter
from speaking_loop.eval_cases import cases
from speaking_loop.core import Profile
from speaking_loop.providers import OllamaProvider
from speaking_loop.transfer_assessment import evaluate
def metrics(rows):
    positive=[r for r in rows if r["expected"]=="demonstrated"]
    negative=[r for r in rows if r["expected"]=="needs_practice"]
    def rate(n,d):
        return n/d if d else None
    return {"positive_recall":rate(sum(r["actual"]=="demonstrated" for r in positive),len(positive)),
            "false_accept_rate":rate(sum(r["actual"]=="demonstrated" for r in negative),len(negative)),
            "uncertain_rate":rate(sum(r["actual"]=="uncertain" for r in rows),len(rows)),
            "execution_error_rate":rate(sum(r["actual"]=="execution_error" for r in rows),len(rows)),
            "accuracy":rate(sum(r["match"] for r in rows),len(rows))}

def acceptance(rows):
    expected={c["id"]:c for c in cases()}
    ids=[r["id"] for r in rows]
    complete=len(ids)==len(expected) and set(ids)==set(expected) and all(
        r["expected"]==expected[r["id"]]["expected"] and r["target"]==expected[r["id"]]["target"] for r in rows)
    m=metrics(rows)
    groups={k:metrics([r for r in rows if r["target"]==k]) for k in sorted({r["target"] for r in rows})}
    checks={"complete_seed_set":complete,
            "accuracy_at_least_85_percent":m["accuracy"] is not None and m["accuracy"]>=0.85,
            "positive_recall_at_least_85_percent":m["positive_recall"] is not None and m["positive_recall"]>=0.85,
            "false_accept_at_most_5_percent":m["false_accept_rate"] is not None and m["false_accept_rate"]<=0.05,
            "uncertain_at_most_10_percent":m["uncertain_rate"] is not None and m["uncertain_rate"]<=0.10,
            "zero_execution_errors":m["execution_error_rate"]==0,
            "each_language_accuracy_at_least_75_percent":bool(groups) and all(v["accuracy"]>=0.75 for v in groups.values()),
            "each_language_false_accept_at_most_10_percent":bool(groups) and all(v["false_accept_rate"] is not None and v["false_accept_rate"]<=0.10 for v in groups.values())}
    return {"passed":all(checks.values()),"checks":checks,"scope":"provisional_seed_gate_not_release_approval"}

def run(provider):
    rows=[]
    for c in cases():
        start=time.monotonic()
        try:
            result=evaluate(provider,Profile("benchmark","en",c["target"]),c["skill"],c["utterance"])
            actual=result.outcome
        except Exception:
            actual="execution_error"
        rows.append({**c,"actual":actual,"match":actual==c["expected"],"seconds":round(time.monotonic()-start,3)})
    breakdown={}
    for field in ('target','skill'):
        breakdown[field]={}
        for key in sorted({r[field] for r in rows}):
            group=[r for r in rows if r[field]==key]
            breakdown[field][key]={'total':len(group),'matches':sum(r['match'] for r in group),'errors':sum(r['actual']=='execution_error' for r in group),'metrics':metrics(group)}
    return {"acceptance":acceptance(rows),"metrics":metrics(rows),"breakdown":breakdown,"scope":"unreviewed_seed_benchmark_not_generalization","total":len(rows),"matches":sum(r["match"] for r in rows),"outcomes":dict(Counter(r["actual"] for r in rows)),"rows":rows}
if __name__=="__main__":
    import argparse
    from pathlib import Path
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path)
    parser.add_argument("--strict",action="store_true")
    args=parser.parse_args()
    report=run(OllamaProvider())
    rendered=json.dumps(report,ensure_ascii=False,indent=2)
    if args.output:
        args.output.write_text(rendered,encoding="utf-8")
    else:
        print(rendered)
    if args.strict and not report["acceptance"]["passed"]:
        raise SystemExit(1)
