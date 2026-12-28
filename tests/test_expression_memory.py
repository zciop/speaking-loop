import unittest,tempfile
from pathlib import Path
from datetime import datetime,timezone,timedelta
from speaking_loop.core import Profile
from speaking_loop.expression_memory import ExpressionMemory
class ExpressionTests(unittest.TestCase):
    def test_schedule(self):
        with tempfile.TemporaryDirectory() as d:
            m=ExpressionMemory(str(Path(d)/"db"))
            p=Profile("a","ko","ja")
            now=datetime(2026,12,28,tzinfo=timezone.utc)
            m.record(p,"restaurant","restaurant-01",True,now)
            self.assertEqual(m.review(p,now),[])
            self.assertEqual(len(m.review(p,now+timedelta(days=1))),1)
            self.assertEqual(m.review(Profile("b","ko","ja"),now+timedelta(days=1)),[])
            self.assertEqual(m.review(Profile("a","ko","en"),now+timedelta(days=1)),[])
            m.record(p,"restaurant","restaurant-01",False,now)
            self.assertEqual(len(m.review(p,now)),1)
            with self.assertRaises(ValueError): m.record(p,"hotel","restaurant-01",True,now)
