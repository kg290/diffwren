import unittest

from timeline import positions


class ShiftTests(unittest.TestCase):
    def test_delayed_anchors(self):
        self.assertEqual(list(positions(["5", "12"], delay=3)), [8, 15])
