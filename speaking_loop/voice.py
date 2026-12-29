"""Optional local speech recognition; transcription is not pronunciation scoring."""
import tempfile
from speaking_loop.voice_feedback import feedback
from pathlib import Path
from functools import lru_cache
from threading import Lock

LANGUAGE_CODES={"vi":"vi","th":"th","es":"es","fr":"fr","de":"de","ko":"ko","en":"en","ja":"ja","zh-Hans":"zh","zh-Hant":"zh"}
MAX_BYTES=8*1024*1024
_lock=Lock()

@lru_cache(maxsize=1)
def model():
    from faster_whisper import WhisperModel
    return WhisperModel("small",device="cpu",compute_type="int8")

def transcribe(audio: bytes,target: str):
    if target not in LANGUAGE_CODES:
        raise ValueError("Unsupported language")
    if not audio or len(audio)>MAX_BYTES:
        raise ValueError("Invalid audio size")
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/"audio"
        path.write_bytes(audio)
        with _lock:
            segments,info=model().transcribe(str(path),language=LANGUAGE_CODES[target],vad_filter=True)
            if info.duration>60:
                raise ValueError("Audio exceeds 60 seconds")
            spans=[{"start":round(s.start,3),"end":round(s.end,3),"text":s.text.strip()} for s in segments if s.text.strip()]
            transcript=" ".join(s["text"] for s in spans).strip()
    try:
        timing=feedback(spans,info.duration)
    except ValueError:
        timing={"scope":"invalid_asr_timing","pronunciation_score":None}
    return {"timing":timing,"segments":spans,"duration_seconds":round(info.duration,3),"transcript":transcript,"status":"recognized" if transcript else "no_speech",
            "pronunciation_score":None,"assessment":"transcription_only"}
