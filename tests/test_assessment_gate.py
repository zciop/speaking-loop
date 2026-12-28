import unittest
from concurrent.futures import ThreadPoolExecutor
from speaking_loop.assessment_gate import assessment_gate

class GateTests(unittest.TestCase):
    def test_concurrent_and_release(self):
        def attempt():
            with assessment_gate("same") as acquired:
                return acquired
        with assessment_gate("same") as acquired:
            self.assertTrue(acquired)
            with ThreadPoolExecutor(max_workers=1) as pool:
                self.assertFalse(pool.submit(attempt).result(timeout=2))
        self.assertTrue(attempt())

    def test_release_after_error(self):
        with self.assertRaises(RuntimeError):
            with assessment_gate("error") as acquired:
                self.assertTrue(acquired)
                raise RuntimeError()
        with assessment_gate("error") as acquired:
            self.assertTrue(acquired)
