import unittest

from timeline import positions


class DelayTests(unittest.TestCase):
    def test_delayed_anchors(self):
        self.assertEqual(list(positions(["5", "12"], delay=3)), [8, 15])

    def test_delayed_initial_gap(self):
        self.assertEqual(list(positions(["+5"], delay=3)), [8])
