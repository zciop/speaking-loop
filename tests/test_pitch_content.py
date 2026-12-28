import unittest,math,io,wave,struct
from speaking_loop.pitch import pitch_contour
from speaking_loop.lessons import lesson,SKILL_CONTEXTS
from speaking_loop.core import LANGUAGES
class ExpandedTests(unittest.TestCase):
    def test_all_contexts(self):
        for target in LANGUAGES:
            for skill,contexts in SKILL_CONTEXTS.items():
                a,b=[lesson(target,c) for c in contexts]
                self.assertEqual(a["skill"],skill)
                self.assertEqual(b["skill"],skill)
                self.assertNotEqual(a["example"],b["example"])
    def test_pitch(self):
        b=io.BytesIO()
        with wave.open(b,"wb") as w:
            w.setparams((1,2,16000,0,"NONE","not compressed"))
            w.writeframes(struct.pack("<8000h",*[int(10000*math.sin(2*math.pi*200*i/16000)) for i in range(8000)]))
        result=pitch_contour(b.getvalue())
        self.assertTrue(result["pitch"])
        self.assertTrue(all(abs(p["hz"]-200)<10 for p in result["pitch"]))
        self.assertIsNone(result["pronunciation_score"])
