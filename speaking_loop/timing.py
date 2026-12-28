import io,wave,struct,math
from speaking_loop.acoustics import measure_wav
def timing(data):
    quality=measure_wav(data)
    with wave.open(io.BytesIO(data),"rb") as w:
        rate=w.getframerate()
        raw=w.readframes(w.getnframes())
    samples=struct.unpack("<"+"h"*(len(raw)//2),raw)
    size=max(1,int(rate*.02))
    active=0
    for i in range(0,len(samples),size):
        frame=samples[i:i+size]
        if math.sqrt(sum(x*x for x in frame)/len(frame))>=327.68:
            active+=len(frame)
    return {"duration_seconds":quality["duration_seconds"],"active_seconds":round(active/rate,3),"quiet_seconds":round((len(samples)-active)/rate,3),"scope":"fixed_energy_threshold_not_speech_detection","threshold_dbfs":-40}
