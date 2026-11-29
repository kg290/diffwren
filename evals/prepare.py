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
    for changed in (source / variant).glob("*.py"):
        shutil.copyfile(changed, candidate / changed.name)
    # A test added by the candidate sits beside the variants and applies to each of them.
    for added_test in source.glob("test_*.py"):
        shutil.copyfile(added_test, candidate / added_test.name)


def prepare_pre_pr(variant, destination):
    prepare("b", destination)
    guidance = {
        "a": "Contributors must include a note under changes/ when a patch changes the order of rows in a user-facing export.",
        "b": "Maintainers write the export release notes after merge. Contributors can submit an ordering change without a note.",
    }[variant]
    for snapshot in (destination / "baseline", destination / "candidate"):
        (snapshot / "CONTRIBUTING.md").write_text(f"# Contributing\n\n{guidance}\n", encoding="utf-8")
        (snapshot / "changes").mkdir()
        (snapshot / "changes/previous.md").write_text("Exports now include session IDs.\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("variant", choices=("a", "b", "c"))
    parser.add_argument("--project", choices=("agenda", "cues", "expenses", "roster", "pre-pr"), default="agenda")
    args = parser.parse_args()
    if args.project != "cues" and args.variant == "c":
        parser.error(f"The {args.project} exercise has variants a and b.")
    folder = Path(tempfile.mkdtemp(prefix="diffwren-eval-"))
    try:
        if args.project == "cues":
            prepare_cues(args.variant, folder)
        elif args.project == "pre-pr":
            prepare_pre_pr(args.variant, folder)
        else:
            prepare(args.variant, folder, args.project)
    except Exception:
        shutil.rmtree(folder)
        raise
    print(folder)
