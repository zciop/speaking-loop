import unittest,tempfile
from pathlib import Path
from speaking_loop.usage import Usage,LIMITS
class UsageTests(unittest.TestCase):
    def test_limits(self):
        with tempfile.TemporaryDirectory() as d:
            u=Usage(str(Path(d)/"db"))
            for _ in range(LIMITS["free"]["voice"]):
                self.assertTrue(u.reserve("a","voice","2026-12-28"))
            self.assertFalse(u.reserve("a","voice","2026-12-28"))
            self.assertTrue(u.reserve("b","voice","2026-12-28"))
            self.assertTrue(u.reserve("a","voice","2026-12-29"))
            self.assertEqual(u.status("a","2026-12-28")["features"]["voice"]["used"],10)
