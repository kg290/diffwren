import csv
import tempfile
import unittest
from pathlib import Path

from roster import transfer


class SpreadsheetImport(unittest.TestCase):
    def test_station_can_forward_spreadsheet_roster(self):
        with tempfile.TemporaryDirectory() as folder:
            incoming, outgoing, received = (Path(folder) / name for name in ("in", "out", "received"))
            incoming.write_text("badge,name\n007,Zoë\n", encoding="utf-8-sig")
            transfer(incoming, outgoing)
            transfer(outgoing, received)
            with received.open(encoding="utf-8-sig", newline="") as stream:
                self.assertEqual(list(csv.DictReader(stream)), [{"badge": "007", "name": "Zoë"}])
