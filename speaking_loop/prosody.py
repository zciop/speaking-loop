"""Descriptive acoustic measurements; no language proficiency inference."""
import math
from statistics import median
def describe(points):
    hz=[p["hz"] for p in points if 70<=p["hz"]<=400]
    if len(hz)<5:
        return {"status":"insufficient","voiced_points":len(hz),"tone_score":None}
    center=median(hz)
    ordered=sorted(hz)
    lo=ordered[int((len(hz)-1)*.1)]
    hi=ordered[int((len(hz)-1)*.9)]
    return {"status":"descriptive","voiced_points":len(hz),"median_hz":round(center,1),"range_semitones":round(12*math.log2(hi/lo),2),"tone_score":None,"stress_score":None}
