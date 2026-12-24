import unittest
from speaking_loop.core import Memory, Profile

class CoreTests(unittest.TestCase):
    def setUp(self):
        self.memory = Memory()
        self.profile = Profile("learner", "ko", "ja")

    def tearDown(self):
        self.memory.close()

    def test_transfer_requires_distinct_contexts(self):
        for _ in range(3):
            self.memory.record(self.profile, "request", "restaurant", True)
        self.assertFalse(self.memory.transfer(self.profile, "request")["transfer_observed"])
        self.memory.record(self.profile, "request", "hotel", True)
        self.assertTrue(self.memory.transfer(self.profile, "request")["transfer_observed"])

    def test_isolation(self):
        self.memory.record(self.profile, "request", "hotel", True)
        for other in (Profile("other", "ko", "ja"), Profile("learner", "ko", "en")):
            self.assertEqual(self.memory.transfer(other, "request")["contexts"], 0)

    def test_review_latest_evidence(self):
        self.memory.record(self.profile, "request", "hotel", False)
        self.assertEqual(self.memory.review(self.profile), ["request"])
        self.memory.record(self.profile, "request", "hotel", True)
        self.assertEqual(self.memory.review(self.profile), [])

    def test_invalid_target(self):
        with self.assertRaises(ValueError):
            Profile("learner", "ko", "unknown")
