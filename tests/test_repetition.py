import unittest
from speaking_loop.repetition import compare
class RepetitionTests(unittest.TestCase):
    def test_case_punctuation(self):
        self.assertEqual(compare("Hello, world!","hello world","en")["alignment"][0]["operation"],"equal")
    def test_missing(self):
        self.assertIn("delete",[a["operation"] for a in compare("Could I have water","Could I water","en")["alignment"]])
    def test_japanese(self):
        self.assertEqual(compare("水をください。","水をください","ja")["alignment"][0]["operation"],"equal")
    def test_empty(self):
        self.assertEqual(compare("hello","","en")["status"],"insufficient")
    def test_no_pronunciation_claim(self):
        self.assertIsNone(compare("你好","你好","zh-Hans")["pronunciation_score"])
