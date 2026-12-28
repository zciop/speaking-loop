import unittest
from speaking_loop.providers import FixtureProvider

class ProviderTests(unittest.TestCase):
    def test_fixture(self):
        self.assertEqual(FixtureProvider().reply([]), "Fixture response")
