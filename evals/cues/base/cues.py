import argparse
import json
import os
from pathlib import Path

from timeline import positions


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--delay", type=int, default=0)
    parser.add_argument("cues", nargs="+")
    args = parser.parse_args()
    sheet = list(positions(args.cues, args.delay))
    preview = Path(os.environ.get("CUE_PREVIEW_DIR", ".studio"))
    preview.mkdir(parents=True, exist_ok=True)
    (preview / "last-preview.json").write_text(json.dumps(sheet), encoding="utf-8")
    print(*sheet, sep="\n")
