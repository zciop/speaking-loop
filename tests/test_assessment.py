import unittest
import tempfile
from pathlib import Path
from speaking_loop.core import Profile
from speaking_loop.assessment import Assessment, assess
from speaking_loop.evidence import Evidence

class Stub:
    def reply(self,messages):
        return '{"outcome":"demonstrated","errors":[],"feedback":"OK","correction":""}'

class AssessmentTests(unittest.TestCase):
    def test_assess(self):
        self.assertEqual(assess(Stub(),Profile("a","ko","ja"),"hotel","タオルをください。").outcome,"demonstrated")

    def test_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            e=Evidence(str(Path(tmp)/"db.sqlite3"))
            p=Profile("a","ko","ja")
            good=Assessment(outcome="demonstrated",errors=[],feedback="OK",correction="")
            bad=Assessment(outcome="needs_practice",errors=["grammar"],feedback="Retry",correction="")
            unknown=Assessment(outcome="uncertain",errors=[],feedback="Unknown",correction="")
            self.assertFalse(e.record(p,"request","hotel",unknown))
            e.record(p,"request","hotel",good)
            e.record(p,"request","restaurant",good)
            self.assertTrue(e.summary(p)["skills"][0]["transfer_observed"])
            e.record(p,"request","hotel",bad)
            e.record(p,"request","hotel",bad)
            self.assertFalse(e.summary(p)["skills"][0]["transfer_observed"])
            self.assertEqual(e.summary(p)["repeated_errors"],{"grammar":2})
            self.assertTrue(e.summary(p)["skills"][0]["review_due"])
            self.assertEqual(e.summary(Profile("b","ko","ja"))["skills"],[])
