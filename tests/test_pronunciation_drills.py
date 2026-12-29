import unittest
from speaking_loop.pronunciation_guides import guide,GUIDES
class DrillTests(unittest.TestCase):
    def test_all_languages(self):
        ids=set()
        for target in GUIDES:
            result=guide(target)
            self.assertEqual(len(result["drills"]),2)
            self.assertIsNone(result["score"])
            for drill in result["drills"]:
                self.assertTrue(drill["text"])
                self.assertNotIn(drill["id"],ids)
                ids.add(drill["id"])
        self.assertEqual(len(ids),20)
