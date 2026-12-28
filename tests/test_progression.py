import unittest
from speaking_loop.core import Profile
from speaking_loop.curriculum import next_activity
from speaking_loop.story import story_state
class ProgressionTests(unittest.TestCase):
    def test_reverse_transfer(self):
        s={"skill":"polite_request","review_due":False,"transfer_observed":False,"demonstrated_contexts":["hotel"]}
        self.assertEqual(next_activity(Profile("a","ko","ja"),{"skills":[s]})["lesson"]["context"],"restaurant")
    def test_sequential_unlock(self):
        s={"skill":"polite_request","transfer_observed":True,"demonstrated_contexts":["restaurant","hotel"]}
        chapters=story_state({"skills":[s]},"friend")["chapters"]
        self.assertEqual(len(chapters),12)
        self.assertEqual([c["unlocked"] for c in chapters[:6]],[True,True,True,False,False,False])
    def test_reverse_does_not_unlock(self):
        s={"skill":"polite_request","transfer_observed":False,"demonstrated_contexts":["hotel"]}
        self.assertFalse(story_state({"skills":[s]},"friend")["chapters"][1]["unlocked"])
