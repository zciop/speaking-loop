import unittest,tempfile
from pathlib import Path
from speaking_loop.core import Profile
from speaking_loop.content_bank import CONTEXTS
from speaking_loop.transfer_tasks import TASKS,transfer_task
from speaking_loop.transfer_assessment import TransferEvidence,Result
class TransferTests(unittest.TestCase):
    def test_novel(self):
        self.assertEqual(len(TASKS),12)
        self.assertEqual(len({transfer_task(k)['context'] for k in TASKS}),12)
        for skill in TASKS:
            task=transfer_task(skill)
            self.assertNotIn(task["context"],CONTEXTS)
            self.assertIsNone(task["example"])
    def test_isolation(self):
        with tempfile.TemporaryDirectory() as d:
            e=TransferEvidence(str(Path(d)/"db"))
            p=Profile("a","ko","ja")
            e.record(p,"clarification",Result(outcome="uncertain",feedback="unclear"))
            self.assertFalse(e.summary(p)["validated"])
            self.assertEqual(e.summary(p)["results"][0]["outcome"],"uncertain")
            self.assertEqual(e.summary(Profile("b","ko","ja"))["results"],[])

    def test_skill_aggregation(self):
        with tempfile.TemporaryDirectory() as d:
            e=TransferEvidence(str(Path(d)/"db"))
            p=Profile("a","ko","ja")
            result=Result(outcome="demonstrated",feedback="ok")
            for task in ("request_gallery","request_gallery","request_pool"):
                e.record(p,task,result)
            row=e.summary(p)["skills"][0]
            self.assertEqual(row["skill"],"polite_request")
            self.assertEqual(row["demonstrated"],3)
            self.assertEqual(len(row["successful_tasks"]),2)

    def test_latest_outcome(self):
        with tempfile.TemporaryDirectory() as d:
            e=TransferEvidence(str(Path(d)/"db"))
            p=Profile("a","ko","ja")
            e.record(p,"request_gallery",Result(outcome="demonstrated",feedback="ok"))
            e.record(p,"request_gallery",Result(outcome="needs_practice",feedback="retry"))
            self.assertEqual(e.summary(p)["latest"],[{"task_id":"request_gallery","outcome":"needs_practice"}])
            self.assertEqual(e.summary(Profile("b","ko","ja"))["latest"],[])
