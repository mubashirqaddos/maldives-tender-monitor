import unittest
from tender_demo import Tender, categorise, deduplicate
class TenderDemoTest(unittest.TestCase):
    def test_categorise(self):
        self.assertEqual(categorise("Supply of computer equipment"), "supply")
    def test_deduplicate_ignores_punctuation(self):
        items=[Tender("Road Renovation!","Council","2026-01-10"),Tender("Road renovation","Council","2026-01-10")]
        self.assertEqual(len(deduplicate(items)),1)
if __name__=="__main__": unittest.main()
