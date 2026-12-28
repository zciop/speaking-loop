import unittest,tempfile,json
from pathlib import Path
from unittest.mock import patch
from fastapi.testclient import TestClient
from speaking_loop import api
class LearningFlow(unittest.TestCase):
    def test_learning_to_story(self):
        with tempfile.TemporaryDirectory() as d,patch.object(api,"DB_PATH",str(Path(d)/"db")),patch.dict("os.environ",{"SPEAKING_LOOP_PROVIDER":"ollama"}),patch.object(api.OllamaProvider,"reply",return_value=json.dumps({"outcome":"demonstrated","errors":[],"feedback":"OK","correction":""})):
            with TestClient(api.app) as c:
                p={"learner_id":"a","native":"ko","target":"ja"}
                story={**p,"character":"friend"}
                self.assertEqual(c.post("/story/choose",json={**story,"chapter":"hotel","choice":"ask_towel"}).status_code,422)
                for context in ("restaurant","hotel"):
                    r=c.post("/assess",json={**p,"context":context,"utterance":"test fixture"})
                    self.assertEqual(r.status_code,200)
                    self.assertTrue(r.json()["recorded"])
                self.assertEqual(c.post("/curriculum/next",json=p).json()["lesson"]["context"],"shop")
                self.assertTrue(c.post("/story",json=story).json()["chapters"][2]["unlocked"])
                self.assertEqual(c.post("/story/choose",json={**story,"chapter":"shop","choice":"ask_price"}).status_code,200)
                self.assertEqual(c.post("/story",json=story).json()["choices"]["shop"],"ask_price")
                self.assertEqual(c.post("/learning-summary",json={**p,"target":"en"}).json()["skills"],[])
