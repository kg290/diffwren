import csv
import sys
from pathlib import Path

from wire import INPUT_ENCODING, OUTPUT_ENCODING


def transfer(source, destination):
    with source.open(encoding=INPUT_ENCODING, newline="") as stream:
        rows = [(row["badge"], row["name"]) for row in csv.DictReader(stream)]
    with destination.open("w", encoding=OUTPUT_ENCODING, newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["badge", "name"])
        writer.writerows(rows)


if __name__ == "__main__":
    transfer(Path(sys.argv[1]), Path(sys.argv[2]))
