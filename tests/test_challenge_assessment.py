import unittest,json
from speaking_loop.challenge_assessment import evaluate
from speaking_loop.core import Profile
class Stub:
    def __init__(self,base,extension):
        self.result={"base":base,"extension":extension,"feedback":"test"}
    def reply(self,messages):
        return json.dumps(self.result)
class ChallengeAssessmentTests(unittest.TestCase):
    def test_extension_required(self):
        p=Profile("a","ko","ja")
        self.assertFalse(evaluate(Stub("demonstrated","uncertain"),p,"hotel","independent","test")["completed"])
        self.assertTrue(evaluate(Stub("demonstrated","demonstrated"),p,"hotel","independent","test")["completed"])
    def test_inconsistent(self):
        with self.assertRaises(ValueError):
            evaluate(Stub("demonstrated",None),Profile("a","ko","ja"),"hotel","independent","test")
    def test_starter(self):
        self.assertTrue(evaluate(Stub("demonstrated",None),Profile("a","ko","ja"),"hotel","starter","test")["completed"])
