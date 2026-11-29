import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout

from report import main


class ExportTotals(unittest.TestCase):
    def test_bank_export_total(self):
        with tempfile.TemporaryDirectory() as folder:
            export = os.path.join(folder, "export.csv")
            with open(export, "w", encoding="utf-8", newline="") as stream:
                stream.write("date,amount\n2026-03-01,12.50\n2026-03-02,3.25\n")
            output = io.StringIO()
            with redirect_stdout(output):
                main(["--file", export])
        self.assertEqual(output.getvalue().strip(), "15.75")
