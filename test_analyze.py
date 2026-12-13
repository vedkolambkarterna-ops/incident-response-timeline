import unittest
from analyze import analyze
class Tests(unittest.TestCase):
    def test_duplicate(self):
        a = dict(id="1",timestamp="2026-01-01T10:00:00Z")
        self.assertEqual(analyze([a,a])["duplicates"],1)
    def test_conflict(self):
        a = dict(id="1",timestamp="2026-01-01T10:00:00Z")
        self.assertEqual(len(analyze([a,{**a,"source":"other"}])["conflicts"]),1)
    def test_naive(self):
        with self.assertRaises(ValueError):
            analyze([dict(id="1",timestamp="2026-01-01T10:00:00")])
