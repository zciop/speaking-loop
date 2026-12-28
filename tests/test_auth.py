import unittest,tempfile
from pathlib import Path
from speaking_loop.auth import Auth
class AuthTests(unittest.TestCase):
    def test_lifecycle(self):
        with tempfile.TemporaryDirectory() as d:
            a=Auth(str(Path(d)/"db"))
            user=a.register("Alice","long-password-123")
            with self.assertRaises(ValueError): a.register("alice","long-password-123")
            with self.assertRaises(ValueError): a.login("alice","wrong-password")
            token,learner=a.login("alice","long-password-123")
            self.assertEqual(learner,user)
            self.assertEqual(a.resolve(token),user)
            a.logout(token)
            self.assertIsNone(a.resolve(token))
