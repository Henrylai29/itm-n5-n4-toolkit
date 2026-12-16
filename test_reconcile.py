import unittest
from pathlib import Path
from reconcile import compare, read

base = Path(__file__).parent
old, new = [read(base / name) for name in ("before.csv", "after.csv")]


class TestComparison(unittest.TestCase):
    def test_window_and_scores(self):
        self.assertEqual(compare(old, new)["source_status"],
                         dict(matched=1, score_differs=1, no_candidate=1))

    def test_duplicates(self):
        self.assertEqual(compare(old[:1]*2, new)["source_status"],
                         dict(duplicate_source_id=2))

    def test_many_to_one(self):
        other = ("other", *old[0][1:])
        self.assertEqual(compare([old[0], other], new)["source_status"], dict(ambiguous=2))

    def test_one_to_many(self):
        self.assertEqual(compare(old[:1], new*2)["source_status"], dict(ambiguous=1))

    def test_level(self):
        changed = (*old[0][:2], "N4", *old[0][3:])
        self.assertEqual(compare([changed], new)["source_status"], dict(no_candidate=1))
