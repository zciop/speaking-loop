import unittest,tempfile
from pathlib import Path
from speaking_loop.core import Profile
from speaking_loop.goals import Goals
class GoalsTests(unittest.TestCase):
    def test_persistence(self):
        with tempfile.TemporaryDirectory() as d:
            path=str(Path(d)/"db")
            p=Profile("a","ko","ja")
            Goals(path).set(p,"study","guided",20)
            x=Goals(path).plan(p)
            self.assertEqual((x["goal"],x["level"],x["minutes"]),("study","guided",20))
            self.assertEqual(Goals(path).plan(Profile("a","ko","en"))["goal"],"travel")
            self.assertEqual(Goals(path).plan(Profile("b","ko","ja"))["level"],"starter")
    def test_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                Goals(str(Path(d)/"db")).set(Profile("a","ko","ja"),"bad","starter",10)
