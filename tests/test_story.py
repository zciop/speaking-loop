import unittest
from speaking_loop.story import story_state
class StoryTests(unittest.TestCase):
    def test_initial(self):
        self.assertFalse(story_state({"skills":[]},"friend")["chapters"][1]["unlocked"])
    def test_unlock(self):
        s={"skills":[{"skill":"polite_request","successful_contexts":1}]}
        self.assertTrue(story_state(s,"friend")["chapters"][1]["unlocked"])
    def test_invalid_character(self):
        with self.assertRaises(ValueError):
            story_state({"skills":[]},"invalid")
