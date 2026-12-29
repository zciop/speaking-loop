"""Descriptive recognition evidence, never a pronunciation grade."""
def feedback(segments, duration):
    if not 0 < duration <= 60:
        raise ValueError("Invalid duration")
    intervals=[]
    for s in segments:
        start,end=float(s["start"]),float(s["end"])
        if not 0 <= start <= end <= duration+0.1:
            raise ValueError("Invalid segment timing")
        intervals.append((min(start,duration),min(end,duration)))
    merged=[]
    for start,end in sorted(intervals):
        if merged and start<=merged[-1][1]:
            merged[-1]=(merged[-1][0],max(end,merged[-1][1]))
        else:
            merged.append((start,end))
    gaps=[round(b[0]-a[1],3) for a,b in zip(merged,merged[1:])]
    return {"recognized_span_seconds":round(sum(b-a for a,b in merged),3),
            "inter_segment_gaps_seconds":gaps,
            "scope":"asr_segment_timing_not_speech_detection",
            "pronunciation_score":None}
