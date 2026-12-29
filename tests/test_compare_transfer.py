import unittest
from scripts.compare_transfer import compare
from scripts.eval_transfer import fingerprint
from speaking_loop.eval_cases import cases

class CompareTests(unittest.TestCase):
    def report(self):
        seed=list(cases())
        return {"metadata":{"seed_sha256":fingerprint(seed)},"rows":[{**c,"actual":c["expected"],"match":True} for c in seed]}
    def test_regression(self):
        a,b=self.report(),self.report()
        b["rows"][0]["actual"]="execution_error"
        result=compare(a,b)
        self.assertEqual(result["regressions"],[b["rows"][0]["id"]])
        self.assertLess(result["delta"]["accuracy"],0)
        self.assertFalse(result["after_acceptance"]["passed"])
    def test_incomplete(self):
        a,b=self.report(),self.report()
        b["rows"].pop()
        with self.assertRaises(ValueError):
            compare(a,b)
