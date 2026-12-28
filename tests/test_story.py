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

    def test_optional_chapters(self):
        from speaking_loop.journey import CHOICES
        chapters=story_state({"skills":[]},"friend")["chapters"]
        self.assertEqual(len(chapters),12)
        self.assertEqual({c["id"] for c in chapters},set(CHOICES))
        self.assertFalse(next(c for c in chapters if c["id"]=="cafe")["unlocked"])
        chapters=story_state({"skills":[{"skill":"polite_request","transfer_observed":True}]},"friend")["chapters"]
        self.assertTrue(next(c for c in chapters if c["id"]=="cafe")["unlocked"])
