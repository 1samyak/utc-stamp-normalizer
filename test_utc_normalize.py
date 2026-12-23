import unittest
from utc_normalize import normalize


class StampTests(unittest.TestCase):
    def test_india_offset(self):
        self.assertEqual(normalize("2026-01-01T12:30:00+05:30"), "2026-01-01T07:00:00Z")

    def test_previous_day(self):
        self.assertEqual(normalize("2026-01-01T01:00:00+05:30"), "2025-12-31T19:30:00Z")

    def test_fraction(self):
        self.assertEqual(normalize("2026-01-01T00:00:00.123456Z"), "2026-01-01T00:00:00.123456Z")

    def test_reject_naive(self):
        for value in ("2026-01-01", "2026-01-01T01:00:00"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                normalize(value)

    def test_bad_dates_offsets(self):
        for value in ("2026-02-30T00:00:00Z", "2026-01-01T00:00:00+01:99"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                normalize(value)


if __name__ == "__main__":
    unittest.main()
