import unittest
from speaking_loop.challenges import challenge,TASKS
from speaking_loop.core import LANGUAGES
class ChallengeTests(unittest.TestCase):
    def test_all_variants(self):
        for target in LANGUAGES:
            for context in TASKS:
                for level in ("starter","guided","independent"):
                    with self.subTest(target=target,context=context,level=level):
                        x=challenge(target,context,level)
                        self.assertEqual(bool(x["example"]),level=="starter")
                        self.assertEqual(bool(x["hint"]),level=="guided")
                        self.assertEqual(bool(x["extension"]),level=="independent")
    def test_invalid(self):
        with self.assertRaises(ValueError):
            challenge("ja","restaurant","unknown")
