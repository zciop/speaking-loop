import unittest
from speaking_loop.core import LANGUAGES
from speaking_loop.pronunciation_guides import guide
class GuideTests(unittest.TestCase):
    def test_coverage(self):
        for target in LANGUAGES:
            x=guide(target)
            self.assertTrue(x["instruction"])
            self.assertIsNone(x["score"])
    def test_invalid(self):
        with self.assertRaises(ValueError): guide("unknown")
