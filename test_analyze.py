import unittest
from analyze import analyze
class Tests(unittest.TestCase):
    def test_repeated_conflict_is_a_duplicate(self):
        first = dict(id="1", timestamp="2026-01-01T10:00:00Z", source="auth")
        other = dict(first, source="endpoint")
        result = analyze([first, other, dict(other, timestamp="2026-01-01T11:00:00+01:00")])
        self.assertEqual(result["duplicates"], 1)
        self.assertEqual(len(result["conflicts"]), 1)
        self.assertEqual(result["timeline"][0]["source"], "auth")

    def test_duplicate(self):
        a = dict(id="1",timestamp="2026-01-01T10:00:00Z")
        self.assertEqual(analyze([a,a])["duplicates"],1)
    def test_conflict(self):
        a = dict(id="1",timestamp="2026-01-01T10:00:00Z")
        self.assertEqual(len(analyze([a,{**a,"source":"other"}])["conflicts"]),1)
    def test_naive(self):
        with self.assertRaises(ValueError):
            analyze([dict(id="1",timestamp="2026-01-01T10:00:00")])
