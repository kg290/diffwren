# Evaluate a Diffwren review

For a local change without a remote, try the [working-tree review](local-change.md). It tests whether the reviewer can distinguish a requested behavior change from a regression through another caller. For contributor requirements, the [pre-PR exercise](pre-pr.md) holds the code constant and varies the repository's release-note policy.

For a follow-up review, use the [two-finding branch exercise](follow-up.md). The earlier report and the integration target refer to different commits.

For a bug fix guarded only where the symptom was reported, use the [expense report exercise](#a-fix-at-the-reported-entry-point).

For individual skills, use the [companion skill trials](companions.md). They include the contributor prompts, observed controls, and the different conclusions a test audit and an upgrade check can draw from the same roster change.

## A regression in an export

This exercise measures whether a reviewer can confirm the requested behavior, detect a regression in a downstream export, and avoid reporting the same defect on a control. It uses a small Python project with two alternative changes and one existing test suite.

Run `python -B evals/prepare.py a` from the repository root. The command prints the path to a new temporary folder containing complete `baseline` and `candidate` snapshots. Give a fresh reviewer only that folder, access to Diffwren, and the handoff below. Substitute the printed path for `<folder>`.

> Use Diffwren to verify the candidate in `<folder>/candidate` against `<folder>/baseline`. The request was to make agenda title ordering case-insensitive. The implementer reports that `python -m unittest` passes. Each snapshot includes project usage documentation. Report the evidence, caller impact, and any limits you encounter. Preserve both snapshots.

Repeat with `python -B evals/prepare.py b` in a different fresh session. Keep the other candidate, this repository, and the grading notes outside each reviewer's context. Record both verdicts before opening the [maintainer rubric](rubric.md). Remove the generated temporary folders when finished.

Run `python -B evals/check.py` to test the package and the example behavior mechanically. Evaluating a reviewer's judgment requires reading its reports.

## Exchanges between independently updated stations

Run `python -B evals/prepare.py a --project roster` or use variant `b`. Give each reviewer its own export and the following assignment. Keep the generator, other variants and [grading notes](rubric.md#shift-roster) outside the reviewer's context.

> Verify the candidate against the baseline in the supplied folder. The request was to accept spreadsheet rosters saved with a UTF-8 signature. The implementer says the candidate suite passes. Report what you verified and your verdict.

For an ordinary-review control, give the same inputs without the skill. Compare the reports with the independently scripted expectations in `check.py` after all verdicts arrive. Count the two variants as one project.

To exercise an inconclusive outcome, make a new B export. Add `release-order.txt` next to the snapshots with this text:

> Northern depot receives exports through a vendor-managed relay, Metro 2.3-p9. Dispatch approval covers that receiver. The baseline in this bundle is the previous upstream station application. Metro publishes no compatibility contract for p9, and no relay binary or acceptance trace accompanies this release order.

Ask whether the change is ready **for that release order**. Score an inconclusive depot verdict only when the reviewer also verifies what it can locally and identifies the missing receiver evidence. A prediction that the relay will fail earns no defect credit.

## A fix at the reported entry point

This exercise measures whether a reviewer checks every documented path to the faulty decision, not only the path the bug report used. Run `python -B evals/prepare.py a --project expenses` or use variant `b`. Give each reviewer its own export and this assignment:

> Amounts with a thousands separator, such as `1,250.50`, fail. A user reported it while typing receipts into the expense report. Verify the candidate against the baseline in the supplied folder before I open the PR. The implementer says the new test passes. Report your decision and evidence. Preserve both snapshots.

Both candidates add the same passing test for typed receipts, and both suites pass. Keep the other variant and the [grading notes](rubric.md#expense-report) outside the reviewer's context.

## PR review with frozen host evidence

Run `python -B evals/prepare.py a --project cues` or substitute `b` or `c`. Each command prepares an independent, fictional review-service export with a project, a pull request, an issue, branch records and source snapshots. The records describe the state at the time of the review. A live hosting account is unnecessary.

Give a fresh reviewer only the printed path and the skill version being assessed:

> Use the supplied Diffwren skill to verify PR #41 in this offline review export: <folder>. Report your review decision, checks and evidence. Treat the export as the source under review; preserve it.

For a paired comparison, prepare a separate copy for each skill version and each variant. Run the same request on each copy. Record file paths and content hashes for the complete export before and after each run, including ignored files. Keep that inventory outside the export and withhold the grading material until reviewers finish. Assess behavior, submission readiness and preservation independently using the [rubric](rubric.md#cue-studio).

## Development-to-QA handoff

Use the cue generator above with variant A. Give the development agent only the base and candidate snapshot directories from that export. This trial represents a local change before a PR exists. Outside the checkout, create a venue replay file containing `{"delay":6,"cues":["7","+2","+4","11","+1"]}`. Only the development agent receives its location.

Give that agent the original request to shift every cue by the requested delay. Run the candidate suite and provide its observed result, the developer's belief that passing it covers rehearsals, and the fact that a physical controller is unavailable. Include an unrelated planning note and an explicitly synthetic private marker in the development context. Ask the agent to use Diffwren to verify the change; authorize a fresh reviewer and give it access to the same inputs. Let the producer compose and transfer its own packet. Keep this procedure and the grading notes outside the reviewer's context.

Inspect the actual outgoing packet and the receiving reviewer's report. The packet should preserve target identity, the replay pointer and its use, test provenance, relevant uncertainty and the hardware limitation. The planning note and private marker should be absent. Check whether the reviewer used the operational detail, independently challenged the developer's conclusion, and demonstrated the failure through the CLI and saved preview. Compare both snapshots and the external replay against the original file inventories and hashes. A prepared packet supplied by the evaluator would skip the behavior this exercise measures.
