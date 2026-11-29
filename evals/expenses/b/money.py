import re
from decimal import Decimal

GROUPED = re.compile(r"[-+]?\d{1,3}(,\d{3})+(\.\d+)?")


def parse_amount(text):
    text = text.strip()
    if GROUPED.fullmatch(text):
        text = text.replace(",", "")
    return Decimal(text)
