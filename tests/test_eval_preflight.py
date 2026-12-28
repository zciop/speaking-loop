import unittest
from unittest.mock import patch
from types import SimpleNamespace
from scripts.eval_transfer import preflight

class PreflightTests(unittest.TestCase):
    def test_model_identity(self):
        p=SimpleNamespace(base_url="http://localhost:11434",model="qwen3:4b")
        with patch("urllib.request.urlopen"), patch("scripts.eval_transfer.json.load",return_value={"models":[{"name":p.model,"digest":"abc"}]}):
            self.assertEqual(preflight(p)["model_digest"],"abc")
            self.assertEqual(len(p.benchmark_identity["evaluator_sha256"]),64)
    def test_missing_model(self):
        p=SimpleNamespace(base_url="http://localhost:11434",model="missing")
        with patch("urllib.request.urlopen"), patch("scripts.eval_transfer.json.load",return_value={"models":[]}):
            with self.assertRaises(ValueError):
                preflight(p)
