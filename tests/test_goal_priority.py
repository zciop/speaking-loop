import unittest
from speaking_loop.core import Profile
from speaking_loop.curriculum import next_activity
from speaking_loop.story import story_state
class GoalPriorityTests(unittest.TestCase):
    def test_study_first(self):
        self.assertEqual(next_activity(Profile("a","ko","ja"),{"skills":[]},("classroom","daily"))["lesson"]["skill"],"clarification")
    def test_due_review_first(self):
        s={"skill":"polite_request","review_due":True,"transfer_observed":False}
        self.assertEqual(next_activity(Profile("a","ko","ja"),{"skills":[s]},("classroom","daily"))["reason"],"review_due")
    def test_character_missions(self):
        self.assertNotEqual(story_state({"skills":[]},"friend")["chapters"][0]["mission"],story_state({"skills":[]},"coach")["chapters"][0]["mission"])
