"""Text alignment of ASR output, never acoustic pronunciation grading."""
import re,unicodedata
from difflib import SequenceMatcher
from speaking_loop.core import LANGUAGES
def units(text,target):
    text=unicodedata.normalize("NFC",text).casefold()
    if target in ("ja","zh-Hans","zh-Hant","th"):
        return [c for c in text if unicodedata.category(c)[0] in "LMN"]
    return re.findall(r"[^\W_]+",text,flags=re.UNICODE)
def compare(reference,transcript,target):
    if target not in LANGUAGES or max(len(reference),len(transcript))>2000:
        raise ValueError("Unsupported comparison")
    a,b=units(reference,target),units(transcript,target)
    if not a or not b:
        return {"status":"insufficient","alignment":[],"pronunciation_score":None}
    return {"status":"compared","alignment":[{"operation":op,"expected":" ".join(a[i:j]),"recognized":" ".join(b[k:l])} for op,i,j,k,l in SequenceMatcher(None,a,b,autojunk=False).get_opcodes()],"scope":"asr_text_only","pronunciation_score":None}
