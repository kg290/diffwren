# Shift roster

Dispatchers run `python roster.py INPUT.csv OUTPUT.csv` to exchange a shift roster between stations. Each output is another station's input. Stations update independently, so exchanges between the current and previous release in either direction must preserve every badge and name. Run the tests with `python -m unittest`.
