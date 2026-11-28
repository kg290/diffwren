"""Materialize a frozen review-service export; no hosting account is required."""

import json
import shutil
from pathlib import Path


def prepare_cues(variant, destination):
    source = Path(__file__).resolve().parent / "cues"
    host = destination / "provider"
    host.mkdir()
    snapshots = destination / "snapshots"
    base = snapshots / "r102"
    head = snapshots / "r108"
    shutil.copytree(source / "base", base, ignore=shutil.ignore_patterns("__pycache__", ".studio"))
    shutil.copytree(base, head)
    implementation = "a" if variant == "a" else "b"
    shutil.copyfile(source / implementation / "timeline.py", head / "timeline.py")
    shutil.copyfile(source / "test_delay.py", head / "test_delay.py")

    issue = {"number": 18, "title": "Cue sheet delay is ignored", "state": "open"}
    pr = {
        "number": 41,
        "title": "Apply the requested delay to rehearsal cues",
        "state": "open",
        "base_branch": "main",
        "merge_base": base.name,
        "head": head.name,
        "issue": 18,
        "mergeable": True,
        "body": "Delay applies to cue sheets. The candidate's unit tests pass.",
    }
    target = base
    records = {"issue-18": issue, "pr-41": pr}
    if variant in ("a", "c"):
        target = snapshots / "r114"
        shutil.copytree(base, target)
        shutil.copyfile(source / "b" / "timeline.py", target / "timeline.py")
        shutil.copyfile(source / "test_target_delay.py", target / "test_shift.py")
        pr["mergeable"] = False
        issue.update(state="closed", closed_by=46)
        records["pr-46"] = {
            "number": 46,
            "title": "Account for show start time",
            "state": "merged",
            "merge_revision": target.name,
            "closes": 18,
        }
    records["branch-main"] = {"name": "main", "revision": target.name}
    for name, record in records.items():
        (host / (name + ".json")).write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")

    for snapshot in snapshots.iterdir():
        preview = snapshot / ".studio"
        preview.mkdir()
        (preview / "last-preview.json").write_text("[41, 43]\n", encoding="utf-8")
    (destination / "README.md").write_text(
        "# Cue Studio review export\n\n"
        "The provider directory holds an offline capture of the review service. "
        "Revision IDs refer to directories under snapshots. Evaluate the requested pull "
        "request against this capture. Each snapshot contains the project usage guide.\n",
        encoding="utf-8",
    )
