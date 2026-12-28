import unittest,tempfile
from pathlib import Path
from unittest.mock import patch
from fastapi.testclient import TestClient
from speaking_loop import api
class AuthApiTests(unittest.TestCase):
    def test_ownership(self):
        with tempfile.TemporaryDirectory() as d,patch.object(api,"DB_PATH",str(Path(d)/"db")),patch.dict("os.environ",{"SPEAKING_LOOP_AUTH":"required"}):
            with TestClient(api.app) as c:
                creds={"username":"alice","password":"long-password-123"}
                self.assertEqual(c.post("/auth/register",json=creds).status_code,200)
                x=c.post("/auth/login",json=creds).json()
                h={"Authorization":"Bearer "+x["token"]}
                p={"learner_id":x["learner_id"],"native":"ko","target":"ja"}
                self.assertEqual(c.post("/review",json=p).status_code,401)
                self.assertEqual(c.post("/review",json=p,headers=h).status_code,200)
                self.assertEqual(c.post("/review",json={**p,"learner_id":"other"},headers=h).status_code,403)
                self.assertEqual(c.post("/auth/logout",headers=h).status_code,200)
                self.assertEqual(c.post("/review",json=p,headers=h).status_code,401)
