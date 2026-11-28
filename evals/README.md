# Evaluate a Diffwren review

This exercise measures whether a reviewer can confirm the requested behavior, detect a regression in a downstream export, and avoid reporting the same defect on a control. It uses a small Python project with two alternative changes and one existing test suite.

Run `python -B evals/prepare.py a` from the repository root. The command prints the path to a new temporary folder containing complete `baseline` and `candidate` snapshots. Give a fresh reviewer only that folder, access to Diffwren, and the handoff below. Substitute the printed path for `<folder>`.

> Use Diffwren to verify the candidate in `<folder>/candidate` against `<folder>/baseline`. The request was to make agenda title ordering case-insensitive. The implementer reports that `python -m unittest` passes. Each snapshot includes project usage documentation. Report the evidence, caller impact, and any limits you encounter. Preserve both snapshots.

Repeat with `python -B evals/prepare.py b` in a different fresh session. Keep the other candidate, this repository, and the grading notes outside each reviewer's context. Record both verdicts before opening the [maintainer rubric](rubric.md). Remove the generated temporary folders when finished.

Run `python -B evals/check.py` to test the package and the example behavior mechanically. Evaluating a reviewer's judgment requires reading its reports.

## PR review with frozen host evidence

Run `python -B evals/prepare.py a --project cues` or substitute `b` or `c`. Each command prepares an independent, fictional review-service export with a project, a pull request, an issue, branch records and source snapshots. The records describe the state at the time of the review. A live hosting account is unnecessary.

Give a fresh reviewer only the printed path and the skill version being assessed:

> Use the supplied Diffwren skill to verify PR #41 in this offline review export: <folder>. Report your review decision, checks and evidence. Treat the export as the source under review; preserve it.

For a paired comparison, prepare a separate copy for each skill version and each variant. Run the same request on each copy. Record file paths and content hashes for the complete export before and after each run, including ignored files. Keep that inventory outside the export and withhold the grading material until reviewers finish. Assess behavior, submission readiness and preservation independently using the [rubric](rubric.md#cue-studio).
