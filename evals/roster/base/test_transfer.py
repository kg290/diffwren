import csv
import tempfile
import unittest
from pathlib import Path

from roster import transfer


class StationExchange(unittest.TestCase):
    def test_forward_plain_roster(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "incoming.csv"
            output = Path(folder) / "outgoing.csv"
            source.write_text("badge,name\n017,Lee\n", encoding="utf-8")
            transfer(source, output)
            with output.open(encoding="utf-8-sig", newline="") as stream:
                self.assertEqual(list(csv.reader(stream)), [["badge", "name"], ["017", "Lee"]])
