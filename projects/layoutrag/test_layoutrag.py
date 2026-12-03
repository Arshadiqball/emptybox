import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import layoutrag

class LayoutRagTests(unittest.TestCase):
    def test_hit_includes_box_and_kind(self):
        store = []
        layoutrag.add_region(store, "paper", 2, (1, 2, 8, 4), "caption", "Figure 1. System diagram")
        hits = layoutrag.cite(store, "paper", "system diagram")
        self.assertEqual(hits[0]["kind"], "caption")
        self.assertEqual(hits[0]["box"], (1, 2, 8, 4))
        self.assertEqual(hits[0]["page"], 2)

    def test_other_document_is_not_returned(self):
        store = []
        layoutrag.add_region(store, "paper", 1, (0, 0, 1, 1), "body", "System diagram")
        self.assertEqual(layoutrag.cite(store, "other", "system"), [])

    def test_flat_box_rejected(self):
        with self.assertRaises(ValueError):
            layoutrag.add_region([], "paper", 1, (0, 0, 0, 1), "body", "text")

    def test_unknown_kind_rejected(self):
        with self.assertRaises(ValueError):
            layoutrag.add_region([], "paper", 1, (0, 0, 1, 1), "margin", "text")

if __name__ == "__main__":
    unittest.main()
