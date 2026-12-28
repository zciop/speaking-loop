import unittest
from speaking_loop.content_bank import practice_bank,CONTEXTS
from speaking_loop.core import LANGUAGES
class ContentBankTests(unittest.TestCase):
    def test_coverage(self):
        count=0
        for target in LANGUAGES:
            for context in CONTEXTS:
                items=practice_bank(target,context)["items"]
                self.assertEqual(len({x["text"] for x in items}),1 if context in ('airport','hospital','cafe','work','friends','phone') else 4,(target,context))
                self.assertTrue(all(x["text"].strip() for x in items))
                count+=len(items)
        self.assertEqual(count,300)
