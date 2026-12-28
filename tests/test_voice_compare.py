import unittest
from speaking_loop.voice_compare import normalize
class CompareTests(unittest.TestCase):
    def test_register_invariance(self):
        a=[{"hz":x} for x in [100,110,120,130,140]]
        b=[{"hz":2*x["hz"]} for x in a]
        self.assertEqual(normalize(a),normalize(b))
        self.assertEqual(len(normalize(a)),20)
    def test_insufficient(self):
        self.assertIsNone(normalize([{"hz":100}]))
