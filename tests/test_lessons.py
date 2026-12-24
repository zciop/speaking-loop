import unittest
from speaking_loop.lessons import lesson
from speaking_loop.characters import messages
from speaking_loop.core import LANGUAGES, Profile

class LessonTests(unittest.TestCase):
    def test_all_variants(self):
        for target in LANGUAGES:
            a,b = lesson(target,"restaurant"),lesson(target,"hotel")
            self.assertEqual(a["skill"],b["skill"])
            self.assertNotEqual(a["example"],b["example"])

    def test_character(self):
        result=messages(Profile("demo","ko","ja"),"friend","daily","こんにちは")
        self.assertEqual(result[-1]["role"],"user")
        self.assertIn("Japanese",result[0]["content"])
