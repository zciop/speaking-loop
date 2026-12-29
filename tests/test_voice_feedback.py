import unittest
from speaking_loop.voice_feedback import feedback

class FeedbackTests(unittest.TestCase):
    def test_overlap_and_gap(self):
        r=feedback([{"start":0,"end":2},{"start":1,"end":3},{"start":4,"end":5}],6)
        self.assertEqual(r["recognized_span_seconds"],4)
        self.assertEqual(r["inter_segment_gaps_seconds"],[1])
        self.assertIsNone(r["pronunciation_score"])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            feedback([{"start":3,"end":2}],5)
    def test_empty(self):
        self.assertEqual(feedback([],5)["recognized_span_seconds"],0)
