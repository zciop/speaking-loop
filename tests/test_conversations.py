import unittest
import tempfile
from pathlib import Path
from speaking_loop.core import Profile
from speaking_loop.conversations import Conversations

class ConversationTests(unittest.TestCase):
    def test_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=str(Path(tmp)/"db.sqlite3")
            p=Profile("a","ko","ja")
            c=Conversations(path)
            for i in range(8):
                c.record(p,"friend","hotel",str(i),"reply")
            c=Conversations(path)
            self.assertEqual(len(c.history(p,"friend","hotel")),12)
            self.assertEqual(c.history(p,"friend","hotel")[0]["content"],"2")
            for other,character,context in [(Profile("b","ko","ja"),"friend","hotel"),(Profile("a","ko","en"),"friend","hotel"),(p,"tutor","hotel"),(p,"friend","restaurant")]:
                self.assertEqual(c.history(other,character,context),[])
            self.assertEqual(len(c.history(p,"friend","hotel",limit=12)),16)
            self.assertEqual(len(c.history(p,"friend","hotel",limit=100)),16)
            c.clear(p)
            self.assertEqual(c.history(p,"friend","hotel"),[])
