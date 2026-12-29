"""Compare complete reports on the same seed without claiming live validation."""
import argparse
import json
from pathlib import Path
from scripts.eval_transfer import acceptance, metrics, fingerprint
from speaking_loop.eval_cases import cases

def compare(before, after):
    seed=list(cases())
    expected={c["id"]:c for c in seed}
    def checked(report):
        if report["metadata"]["seed_sha256"]!=fingerprint(seed):
            raise ValueError("Seed mismatch")
        rows=report["rows"]
        if len(rows)!=len(expected) or {r["id"] for r in rows}!=set(expected):
            raise ValueError("Incomplete or duplicate cases")
        for r in rows:
            if any(r.get(k)!=v for k,v in expected[r["id"]].items()):
                raise ValueError("Case content mismatch")
            if r["actual"] not in ("demonstrated","needs_practice","uncertain","execution_error"):
                raise ValueError("Invalid outcome")
        return [{**r,"match":r["actual"]==r["expected"]} for r in rows]
    a,b=checked(before),checked(after)
    ma,mb=metrics(a),metrics(b)
    old={r["id"]:r for r in a}
    return {"scope":"paired_seed_comparison_not_release_approval",
            "before":ma,"after":mb,
            "delta":{k:mb[k]-ma[k] for k in ma if ma[k] is not None and mb[k] is not None},
            "regressions":[r["id"] for r in b if old[r["id"]]["match"] and not r["match"]],
            "improvements":[r["id"] for r in b if not old[r["id"]]["match"] and r["match"]],
            "before_identity":before["metadata"],"after_identity":after["metadata"],
            "after_acceptance":acceptance(b)}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("before",type=Path)
    parser.add_argument("after",type=Path)
    args=parser.parse_args()
    print(json.dumps(compare(json.loads(args.before.read_text(encoding="utf-8")),json.loads(args.after.read_text(encoding="utf-8"))),ensure_ascii=False,indent=2))
