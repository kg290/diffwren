import io
import unittest
from contextlib import redirect_stdout

from report import main


class HandEnteredReceipts(unittest.TestCase):
    def test_thousands_separator(self):
        output = io.StringIO()
        with redirect_stdout(output):
            main(["1,250.50", "4.25"])
        self.assertEqual(output.getvalue().strip(), "1254.75")
