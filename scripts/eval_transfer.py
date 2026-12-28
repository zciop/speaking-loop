import json,time
from collections import Counter
from speaking_loop.eval_cases import cases
from speaking_loop.core import Profile
from speaking_loop.providers import OllamaProvider
from speaking_loop.transfer_assessment import evaluate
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
    return {"scope":"unreviewed_seed_benchmark_not_generalization","total":len(rows),"matches":sum(r["match"] for r in rows),"outcomes":dict(Counter(r["actual"] for r in rows)),"rows":rows}
if __name__=="__main__":
    print(json.dumps(run(OllamaProvider()),ensure_ascii=False,indent=2))
