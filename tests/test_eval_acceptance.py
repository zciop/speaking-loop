import unittest
from speaking_loop.eval_cases import cases
from scripts.eval_transfer import acceptance

class AcceptanceTests(unittest.TestCase):
    def rows(self):
        return [{**c,"actual":c["expected"],"match":True} for c in cases()]
    def test_complete_perfect_seed(self):
        self.assertTrue(acceptance(self.rows())["passed"])
    def test_missing_or_duplicate_case(self):
        rows=self.rows()
        self.assertFalse(acceptance(rows[:-1])["passed"])
        self.assertFalse(acceptance(rows[:-1]+[rows[0]])["passed"])
    def test_false_acceptance(self):
        rows=self.rows()
        for r in rows:
            if r["expected"]=="needs_practice":
                r.update(actual="demonstrated",match=False)
        self.assertFalse(acceptance(rows)["checks"]["false_accept_at_most_5_percent"])
    def test_error_even_with_high_accuracy(self):
        rows=self.rows()
        rows[0].update(actual="execution_error",match=False)
        self.assertFalse(acceptance(rows)["passed"])
