import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace
from scripts.eval_transfer import run
from speaking_loop.eval_cases import cases

class ResumeTests(unittest.TestCase):
    def test_resume_and_identity(self):
        with TemporaryDirectory() as d:
            path=Path(d)/"checkpoint.json"
            provider=SimpleNamespace(model="test")
            seed=list(cases())[:2]
            with patch("scripts.eval_transfer.cases",return_value=seed):
                with patch("scripts.eval_transfer.evaluate",side_effect=[SimpleNamespace(outcome=seed[0]["expected"]),RuntimeError()]):
                    self.assertEqual(run(provider,path)["total"],2)
                with patch("scripts.eval_transfer.evaluate",return_value=SimpleNamespace(outcome=seed[1]["expected"])) as evaluate:
                    self.assertEqual(run(provider,path)["matches"],2)
                    self.assertEqual(evaluate.call_count,1)
                with self.assertRaises(ValueError):
                    run(SimpleNamespace(model="other"),path)
