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
    return {"metrics":metrics(rows),"breakdown":breakdown,"scope":"unreviewed_seed_benchmark_not_generalization","total":len(rows),"matches":sum(r["match"] for r in rows),"outcomes":dict(Counter(r["actual"] for r in rows)),"rows":rows}
if __name__=="__main__":
    print(json.dumps(run(OllamaProvider()),ensure_ascii=False,indent=2))
