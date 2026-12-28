import unittest
from scripts.eval_transfer import metrics

class MetricsTests(unittest.TestCase):
    def test_false_accept_and_errors_are_separate(self):
        rows=[{"expected":e,"actual":a,"match":e==a} for e,a in [
            ("demonstrated","demonstrated"),("demonstrated","execution_error"),
            ("needs_practice","demonstrated"),("needs_practice","uncertain")]]
        m=metrics(rows)
        self.assertEqual(m["positive_recall"],0.5)
        self.assertEqual(m["false_accept_rate"],0.5)
        self.assertEqual(m["uncertain_rate"],0.25)
        self.assertEqual(m["execution_error_rate"],0.25)
        self.assertEqual(m["accuracy"],0.25)
    def test_empty_is_not_perfect(self):
        self.assertIsNone(metrics([])["accuracy"])
