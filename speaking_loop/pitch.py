"""Experimental F0 contour; not phoneme, stress or tone grading."""
import math,io,wave,struct
from speaking_loop.acoustics import measure_wav
from speaking_loop.prosody import describe

def pitch_contour(data):
    quality=measure_wav(data)
    with wave.open(io.BytesIO(data),"rb") as w:
        rate=w.getframerate()
        raw=w.readframes(w.getnframes())
    samples=struct.unpack("<"+"h"*(len(raw)//2),raw)
    stride=max(1,rate//8000)
    samples=samples[::stride]
    rate=rate/stride
    size=int(rate*.04)
    hop=int(rate*.10)
    low=max(1,int(rate/400))
    high=int(rate/70)
    points=[]
    for start in range(0,len(samples)-size+1,hop):
        frame=samples[start:start+size]
        mean=sum(frame)/size
        x=[v-mean for v in frame]
        if sum(v*v for v in x)/size<100**2:
            continue
        scores=[]
        for lag in range(low,high+1):
            a,b=x[:-lag],x[lag:]
            denom=math.sqrt(sum(v*v for v in a)*sum(v*v for v in b))
            scores.append(sum(u*v for u,v in zip(a,b))/denom if denom else 0)
        peak=max(scores)
        candidates=[i for i in range(1,len(scores)-1) if scores[i]>=scores[i-1] and scores[i]>=scores[i+1] and scores[i]>=max(.75,peak*.92)]
        if candidates:
            points.append({"seconds":round((start+size/2)/rate,3),"hz":round(rate/(low+candidates[0]),1)})
    return {"quality":quality,"pitch":points,"prosody":describe(points),"scope":"experimental_f0_only","pronunciation_score":None}
