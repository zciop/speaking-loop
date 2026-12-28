import tempfile
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
from speaking_loop import api

class ApiTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.old = api.DB_PATH
        api.DB_PATH = str(Path(self.tmp.name) / "test.sqlite3")
        self.client = TestClient(api.app)

    def tearDown(self):
        self.client.close()
        api.DB_PATH = self.old
        self.tmp.cleanup()

    def test_languages(self):
        self.assertEqual(len(self.client.get("/languages").json()), 10)

    def test_transfer(self):
        data = dict(learner_id="demo", native="ko", target="ja", skill="request", context="restaurant", success=True)
        self.assertFalse(self.client.post("/attempts", json=data).json()["transfer_observed"])
        data["context"] = "hotel"
        self.assertTrue(self.client.post("/attempts", json=data).json()["transfer_observed"])

    def test_invalid_target(self):
        self.assertEqual(self.client.post("/review", json=dict(learner_id="demo",native="ko",target="invalid")).status_code,422)
