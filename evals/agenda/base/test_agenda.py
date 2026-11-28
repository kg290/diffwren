import io
import unittest
from contextlib import redirect_stdout

from agenda import export


class AgendaTests(unittest.TestCase):
    def test_alphabetical_export(self):
        output = io.StringIO()
        with redirect_stdout(output):
            export(["2:Tutorial", "1:Demo"])
        self.assertEqual(output.getvalue().splitlines(), ["1:Demo", "2:Tutorial"])
