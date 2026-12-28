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
