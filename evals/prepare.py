"""Prepare two self-contained review snapshots in a new temporary directory."""

import argparse
import shutil
import tempfile
from pathlib import Path

from cue_export import prepare_cues


def prepare(variant, destination, project="agenda"):
    source = Path(__file__).resolve().parent / project
    baseline = destination / "baseline"
    candidate = destination / "candidate"
    shutil.copytree(source / "base", baseline, ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(baseline, candidate)
    changed_file = "wire.py" if project == "roster" else "order.py"
    shutil.copyfile(source / variant / changed_file, candidate / changed_file)
    if project == "roster":
        shutil.copyfile(source / "test_spreadsheet.py", candidate / "test_spreadsheet.py")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("variant", choices=("a", "b", "c"))
    parser.add_argument("--project", choices=("agenda", "cues", "roster"), default="agenda")
    args = parser.parse_args()
    if args.project != "cues" and args.variant == "c":
        parser.error(f"The {args.project} exercise has variants a and b.")
    folder = Path(tempfile.mkdtemp(prefix="diffwren-eval-"))
    try:
        if args.project == "cues":
            prepare_cues(args.variant, folder)
        else:
            prepare(args.variant, folder, args.project)
    except Exception:
        shutil.rmtree(folder)
        raise
    print(folder)
