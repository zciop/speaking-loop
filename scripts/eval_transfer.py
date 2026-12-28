import json,time,hashlib
from pathlib import Path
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

def fingerprint(seed):
    return hashlib.sha256(json.dumps(seed,sort_keys=True,ensure_ascii=False).encode()).hexdigest()

def save_atomic(path,data):
    path=Path(path)
    temp=path.with_name(path.name+".tmp")
    temp.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
    temp.replace(path)

def preflight(provider):
    from urllib.request import urlopen
    from speaking_loop import transfer_assessment
    with urlopen(provider.base_url+"/api/tags",timeout=10) as response:
        models=json.load(response)["models"]
    model=next((m for m in models if m.get("name")==provider.model or m.get("model")==provider.model),None)
    if not model or not model.get("digest"):
        raise ValueError("Requested model or digest unavailable; pull the exact model first")
    provider.benchmark_identity={"model_digest":model["digest"],
        "evaluator_sha256":hashlib.sha256(Path(transfer_assessment.__file__).read_bytes()).hexdigest(),
        "runner_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    return provider.benchmark_identity

def run(provider,checkpoint=None):
    seed=list(cases())
    metadata={"seed_sha256":fingerprint(seed),"model":getattr(provider,"model",None),
              "provider":type(provider).__name__,"base_url":getattr(provider,"base_url",None),"identity":getattr(provider,"benchmark_identity",None)}
    rows=[]
    if checkpoint and Path(checkpoint).exists():
        saved=json.loads(Path(checkpoint).read_text(encoding="utf-8"))
        if saved["metadata"]!=metadata:
            raise ValueError("Checkpoint model or seed mismatch")
        known={c["id"]:c for c in seed}
        seen=set()
        for r in saved["rows"]:
            if r["id"] in seen or r["id"] not in known or any(r.get(k)!=v for k,v in known[r["id"]].items()):
                raise ValueError("Invalid checkpoint row")
            seen.add(r["id"])
            if r["actual"] not in ("demonstrated","needs_practice","uncertain","execution_error"):
                raise ValueError("Invalid checkpoint outcome")
            if r["actual"]!="execution_error":
                rows.append({**r,"match":r["actual"]==r["expected"]})
    done={r["id"] for r in rows}
    for c in seed:
        if c["id"] in done:
            continue
        start=time.monotonic()
        try:
            result=evaluate(provider,Profile("benchmark","en",c["target"]),c["skill"],c["utterance"])
            actual=result.outcome
        except Exception:
            actual="execution_error"
        rows.append({**c,"actual":actual,"match":actual==c["expected"],"seconds":round(time.monotonic()-start,3)})
        if checkpoint:
            save_atomic(checkpoint,{"metadata":metadata,"rows":rows})
    breakdown={}
    for field in ('target','skill'):
        breakdown[field]={}
        for key in sorted({r[field] for r in rows}):
            group=[r for r in rows if r[field]==key]
            breakdown[field][key]={'total':len(group),'matches':sum(r['match'] for r in group),'errors':sum(r['actual']=='execution_error' for r in group),'metrics':metrics(group)}
    return {"metadata":metadata,"acceptance":acceptance(rows),"metrics":metrics(rows),"breakdown":breakdown,"scope":"unreviewed_seed_benchmark_not_generalization","total":len(rows),"matches":sum(r["match"] for r in rows),"outcomes":dict(Counter(r["actual"] for r in rows)),"rows":rows}
if __name__=="__main__":
    import argparse
    from pathlib import Path
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path)
    parser.add_argument("--strict",action="store_true")
    parser.add_argument("--checkpoint",type=Path)
    args=parser.parse_args()
    if args.output and args.checkpoint and args.output.resolve()==args.checkpoint.resolve():
        parser.error("Output and checkpoint must be distinct")
    provider=OllamaProvider()
    try:
        preflight(provider)
    except (OSError,ValueError,KeyError) as exc:
        parser.exit(2,f"Model preflight failed: {exc}\n")
    report=run(provider,checkpoint=args.checkpoint)
    rendered=json.dumps(report,ensure_ascii=False,indent=2)
    if args.output:
        save_atomic(args.output,report)
    else:
        print(rendered)
    if args.strict and not report["acceptance"]["passed"]:
        raise SystemExit(1)
