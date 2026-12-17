import unittest
from text_diff_summary import summarize
class T(unittest.TestCase):
    def test_same(self): self.assertEqual(summarize("a\nb","a\nb")["similarity"],100.0)
    def test_added(self): self.assertEqual(summarize("a","a\nb")["added"],1)
if __name__=="__main__": unittest.main()
