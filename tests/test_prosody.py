import unittest
from speaking_loop.prosody import describe
class ProsodyTests(unittest.TestCase):
    def test_insufficient(self):
        self.assertEqual(describe([])["status"],"insufficient")
    def test_flat(self):
        x=describe([{"hz":200}]*10)
        self.assertEqual(x["range_semitones"],0)
        self.assertIsNone(x["tone_score"])
    def test_octave(self):
        self.assertEqual(describe([{"hz":100}]*10+[{"hz":200}]*10)["range_semitones"],12)
