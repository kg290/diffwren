import unittest

from timeline import positions


class TimelineTests(unittest.TestCase):
    def test_anchored_sheet(self):
        self.assertEqual(list(positions(["10", "+3", "20"])), [10, 13, 20])
