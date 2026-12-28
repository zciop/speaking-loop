import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from datetime import datetime, timezone, timedelta
from types import SimpleNamespace
from speaking_loop.core import Profile
from speaking_loop.evidence import Evidence

class EvidenceDedupTests(unittest.TestCase):
    def test_same_day_retry_and_context_isolation(self):
        with TemporaryDirectory() as d:
            e=Evidence(str(Path(d)/"test.db"))
            p=Profile("learner","ko","en")
            r=SimpleNamespace(outcome="demonstrated",errors=[])
            now=datetime(2026,12,29,tzinfo=timezone.utc)
            self.assertTrue(e.record(p,"polite_request","restaurant",r,now,"Water please"))
            self.assertTrue(e.already_recorded(p,"polite_request","restaurant"," Water  please ",now))
            self.assertFalse(e.already_recorded(p,"polite_request","hotel","Water please",now))
            self.assertFalse(e.already_recorded(Profile("other","ko","en"),"polite_request","restaurant","Water please",now))
            self.assertFalse(e.already_recorded(p,"polite_request","restaurant","Water please",now+timedelta(days=1)))
            self.assertFalse(e.record(p,"polite_request","restaurant",r,now," Water  please "))
            self.assertEqual(e.summary(p,now)["skills"][0]["due_at"],(now+timedelta(days=1)).isoformat())
            self.assertTrue(e.record(p,"polite_request","hotel",r,now,"Water please"))
            self.assertTrue(e.summary(p,now)["skills"][0]["transfer_observed"])
            self.assertTrue(e.record(p,"polite_request","restaurant",r,now+timedelta(days=1),"Water please"))
