import datetime as dt
import unittest
from sprint_calendar import sprints

class Tests(unittest.TestCase):
    def test_contiguous(self):
        rows = sprints(dt.date(2026, 1, 1), 7, 2)
        self.assertEqual(rows[0][2], dt.date(2026, 1, 7))
        self.assertEqual(rows[1][1], dt.date(2026, 1, 8))

if __name__ == "__main__":
    unittest.main()
