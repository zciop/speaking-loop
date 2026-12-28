import unittest,tempfile
from pathlib import Path
from speaking_loop.core import Profile
from speaking_loop.enrollment import Enrollment
class EnrollmentTests(unittest.TestCase):
    def test_multiple_and_isolation(self):
        with tempfile.TemporaryDirectory() as d:
            path=str(Path(d)/"db")
            e=Enrollment(path)
            p=Profile("a","ko","ja")
            e.set(p,True)
            e.set(p,True)
            e.set(Profile("a","ko","en"),True)
            self.assertEqual([x["target"] for x in Enrollment(path).dashboard(p)["languages"]],["en","ja"])
            self.assertEqual(e.dashboard(Profile("b","ko","ja"))["languages"],[])
            e.set(p,False)
            self.assertEqual(len(e.dashboard(p)["languages"]),1)
