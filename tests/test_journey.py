import unittest,tempfile
from pathlib import Path
from speaking_loop.core import Profile
from speaking_loop.journey import Journey
class JourneyTests(unittest.TestCase):
    def test_persistence_and_isolation(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=str(Path(tmp)/"db")
            p=Profile("a","ko","ja")
            j=Journey(path)
            j.choose(p,"friend","restaurant","ask_menu",["restaurant"])
            j.choose(p,"friend","restaurant","ask_recommendation",["restaurant"])
            self.assertEqual(Journey(path).state(p,"friend"),{"restaurant":"ask_menu"})
            self.assertEqual(j.state(p,"tutor"),{})
            self.assertEqual(j.state(Profile("a","ko","en"),"friend"),{})
            j.clear(p)
            self.assertEqual(j.state(p,"friend"),{})
    def test_locked_and_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            j=Journey(str(Path(tmp)/"db"))
            p=Profile("a","ko","ja")
            with self.assertRaises(ValueError):
                j.choose(p,"friend","hotel","ask_towel",["restaurant"])
            with self.assertRaises(ValueError):
                j.choose(p,"friend","restaurant","invalid",["restaurant"])
