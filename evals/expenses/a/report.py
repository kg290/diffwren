import csv
import sys
from decimal import Decimal

from money import parse_amount


def total(amounts):
    return sum((parse_amount(amount) for amount in amounts), Decimal("0"))


def amounts_from_export(path):
    with open(path, encoding="utf-8", newline="") as stream:
        return [row["amount"] for row in csv.DictReader(stream)]


def main(args):
    if args[:1] == ["--file"]:
        amounts = amounts_from_export(args[1])
    else:
        amounts = [amount.replace(",", "") for amount in args]
    print(f"{total(amounts):.2f}")


if __name__ == "__main__":
    main(sys.argv[1:])
