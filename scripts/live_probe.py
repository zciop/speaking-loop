import argparse,json,time
from pathlib import Path
from speaking_loop.providers import OllamaProvider
from speaking_loop.voice import transcribe
p=argparse.ArgumentParser()
p.add_argument("--audio",type=Path)
p.add_argument("--target",default="ja")
args=p.parse_args()
start=time.monotonic()
reply=OllamaProvider().reply([{"role":"user","content":"Reply with one short Japanese greeting."}])
if not isinstance(reply,str) or not reply.strip(): raise RuntimeError("Empty model response")
print(json.dumps({"model_response":reply,"seconds":round(time.monotonic()-start,2),"quality_validated":False},ensure_ascii=False))
if args.audio:
    start=time.monotonic()
    result=transcribe(args.audio.read_bytes(),args.target)
    print(json.dumps({"voice":result,"seconds":round(time.monotonic()-start,2)},ensure_ascii=False))
