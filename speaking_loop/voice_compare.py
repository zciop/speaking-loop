import math
from statistics import median
from speaking_loop.pitch import pitch_contour
from speaking_loop.timing import timing
def normalize(points,n=20):
    if len(points)<5: return None
    hz=[p["hz"] for p in points]
    center=median(hz)
    values=[12*math.log2(v/center) for v in hz]
    out=[]
    for i in range(n):
        pos=i*(len(values)-1)/(n-1)
        lo=int(pos);hi=min(lo+1,len(values)-1)
        out.append(round(values[lo]+(values[hi]-values[lo])*(pos-lo),2))
    return out
def compare(reference,learner):
    a,b=pitch_contour(reference),pitch_contour(learner)
    x,y=normalize(a["pitch"]),normalize(b["pitch"])
    return {"status":"available" if x is not None and y is not None else "insufficient_voicing",
        "reference_timing":timing(reference),"learner_timing":timing(learner),"reference_contour":x,"learner_contour":y,
        "mean_absolute_difference_semitones":round(sum(abs(i-j) for i,j in zip(x,y))/len(x),2) if x is not None and y is not None else None,
        "scope":"experimental_relative_pitch_shape_not_tone_or_pronunciation_grade","pronunciation_score":None}
