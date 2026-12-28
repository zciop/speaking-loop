import unittest,io,wave,struct
from speaking_loop.core import Profile
from speaking_loop.curriculum import next_activity
from speaking_loop.acoustics import measure_wav

class CurriculumTests(unittest.TestCase):
    def test_starter(self):
        for target in ("ko","en","ja","zh-Hans","zh-Hant","es","fr","de","vi","th"):
            p=Profile("a","ko",target)
            self.assertEqual(next_activity(p,{"skills":[]})["reason"],"introduce")
    def test_transfer(self):
        p=Profile("a","ko","ja")
        s={"skill":"polite_request","review_due":False,"transfer_observed":False}
        self.assertEqual(next_activity(p,{"skills":[s]})["lesson"]["context"],"hotel")
    def test_review(self):
        p=Profile("a","ko","ja")
        s={"skill":"polite_request","review_due":True,"transfer_observed":True}
        self.assertEqual(next_activity(p,{"skills":[s]})["reason"],"review_due")

class AcousticTests(unittest.TestCase):
    def test_silence(self):
        b=io.BytesIO()
        with wave.open(b,"wb") as w:
            w.setparams((1,2,16000,0,"NONE","not compressed"))
            w.writeframes(struct.pack("<16000h",*([0]*16000)))
        x=measure_wav(b.getvalue())
        self.assertEqual(x["duration_seconds"],1)
        self.assertIsNone(x["rms_dbfs"])
        self.assertIsNone(x["pronunciation_score"])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            measure_wav(b"invalid")
