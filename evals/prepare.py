"""Prepare two self-contained review snapshots in a new temporary directory."""

import argparse
import shutil
import tempfile
from pathlib import Path

from cue_export import prepare_cues


def prepare(variant, destination):
    source = Path(__file__).resolve().parent / "agenda"
    baseline = destination / "baseline"
    candidate = destination / "candidate"
    shutil.copytree(source / "base", baseline)
    shutil.copytree(baseline, candidate)
    shutil.copyfile(source / variant / "order.py", candidate / "order.py")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("variant", choices=("a", "b", "c"))
    parser.add_argument("--project", choices=("agenda", "cues"), default="agenda")
    args = parser.parse_args()
    if args.project == "agenda" and args.variant == "c":
        parser.error("The agenda exercise has variants a and b.")
    folder = Path(tempfile.mkdtemp(prefix="diffwren-eval-"))
    try:
        if args.project == "cues":
            prepare_cues(args.variant, folder)
        else:
            prepare(args.variant, folder)
    except Exception:
        shutil.rmtree(folder)
        raise
    print(folder)
