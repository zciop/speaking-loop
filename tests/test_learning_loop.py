import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from datetime import datetime, timezone
from types import SimpleNamespace
from speaking_loop.core import Profile
from speaking_loop.evidence import Evidence
from speaking_loop.curriculum import next_activity

class LearningLoopTests(unittest.TestCase):
    def test_failed_context_drives_review_and_recovery(self):
        with TemporaryDirectory() as d:
            e=Evidence(str(Path(d)/"learning.db"))
            p=Profile("learner","ko","en")
            now=datetime(2026,12,29,tzinfo=timezone.utc)
            fail=SimpleNamespace(outcome="needs_practice",errors=["register"])
            success=SimpleNamespace(outcome="demonstrated",errors=[])
            e.record(p,"polite_request","hospital",fail,now,"wrong")
            summary=e.summary(p,now)
            self.assertEqual(next_activity(p,summary)["lesson"]["context"],"hospital")
            self.assertEqual(next_activity(p,summary)["reason"],"review_due")
            e.record(p,"polite_request","hospital",success,now,"correct")
            summary=e.summary(p,now)
            self.assertEqual(summary["skills"][0]["practice_needed_contexts"],[])
            self.assertFalse(summary["skills"][0]["review_due"])
            self.assertEqual(next_activity(p,summary)["reason"],"transfer_practice")
            self.assertEqual(e.summary(Profile("other","ko","en"),now)["skills"],[])
