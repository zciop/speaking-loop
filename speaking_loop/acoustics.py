"""Basic PCM measurements, not language-specific pronunciation assessment."""
import math
import wave
import io
import struct

def measure_wav(data):
    if not data or len(data)>8*1024*1024:
        raise ValueError("Invalid audio size")
    try:
        with wave.open(io.BytesIO(data),"rb") as w:
            rate=w.getframerate()
            if w.getnchannels()!=1 or w.getsampwidth()!=2 or not 8000<=rate<=48000:
                raise ValueError("Expected mono PCM16 WAV")
            frames=w.getnframes()
            if not 0<frames<=rate*60:
                raise ValueError("Invalid duration")
            raw=w.readframes(frames)
    except (wave.Error,EOFError) as exc:
        raise ValueError("Invalid WAV") from exc
    if len(raw)!=frames*2:
        raise ValueError("Truncated WAV")
    samples=struct.unpack("<"+"h"*frames,raw)
    rms=math.sqrt(sum(x*x for x in samples)/frames)/32768
    return {"duration_seconds":frames/rate,"rms_dbfs":20*math.log10(rms) if rms else None,
            "clipping_fraction":sum(abs(x)>=32767 for x in samples)/frames,
            "pronunciation_score":None,"tone_score":None,"scope":"recording_quality_only"}
