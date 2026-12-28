import unittest,tempfile,sqlite3
from pathlib import Path
from speaking_loop.privacy import manage
from speaking_loop.core import Memory,Profile
class PrivacyTests(unittest.TestCase):
    def test_isolation(self):
        with tempfile.TemporaryDirectory() as d:
            path=str(Path(d)/"db")
            m=Memory(path)
            for user in ("a","b"):
                m.record(Profile(user,"ko","ja"),"skill","hotel",True)
            m.close()
            self.assertEqual(len(manage(path,"a")["attempts"]),1)
            self.assertEqual(manage(path,"a",True)["attempts"],1)
            self.assertEqual(manage(path,"a")["attempts"],[])
            self.assertEqual(len(manage(path,"b")["attempts"]),1)
    def test_empty(self):
        with self.assertRaises(ValueError):
            manage(":memory:"," ")
