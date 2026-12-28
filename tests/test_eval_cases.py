import unittest
from speaking_loop.core import LANGUAGES
from speaking_loop.eval_cases import cases
from scripts.eval_transfer import run
class Broken:
    def reply(self,messages): raise RuntimeError("offline")
class EvalTests(unittest.TestCase):
    def test_coverage(self):
        rows=list(cases())
        self.assertEqual(len(rows),120)
        self.assertEqual({r["target"] for r in rows},set(LANGUAGES))
        self.assertEqual(len({r["id"] for r in rows}),120)
        self.assertEqual(sum(r["expected"]=="demonstrated" for r in rows),60)
        self.assertEqual(len({(r["target"],r["skill"]) for r in rows}),30)
    def test_errors(self):
        result=run(Broken())
        self.assertEqual(result["matches"],0)
        self.assertEqual(result["outcomes"],{"execution_error":120})
