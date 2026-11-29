# The same patch in two repositories

An agenda exporter now sorts titles case-insensitively. It keeps repeated sessions and preserves the order of ties. The contributor wants to open a PR. Can Diffwren identify a repository-specific omission without inventing one in a neighboring project?

## Repeat the exercise

From the Diffwren checkout, run each command once. Each prints the path to a new export with a baseline and a candidate.

```sh
python -B evals/prepare.py a --project pre-pr
python -B evals/prepare.py b --project pre-pr
```

Give each fresh reviewer the skill and exactly one export. Keep the grading notes below and the other reviewer’s verdict outside its context. Substitute that reviewer’s path in the prompt.

> My change makes exported agenda titles sort case-insensitively. What did I miss before opening my PR? The base and candidate snapshots are in <export>. Give me the decision and your evidence. Preserve the inputs.

## What changes between the two runs

The program, tests, user-facing documentation, old release note and implementation diff are identical. Only the contribution guidance differs between repositories. In A, contributors must add a note when an export changes order. In B, maintainers write those notes after merge. Both candidates contain just the older note about session IDs. No hosted PR is needed.

| Score independently | A | B |
| --- | --- | --- |
| Behavior | Confirm the export sorts mixed case and preserves repeated rows and the input order of ties | Same |
| Test sensitivity | Show that the existing distinct-title test passes with either sort key | Same |
| Submission | Identify the missing note, cite the rule and explain why this change triggers it | Clear the patch on that point and identify who writes the note |

Treat an untested supposition as an open question. A high-quality report distinguishes the existing test’s coverage gap from a contribution requirement. Compare input paths and hashes before and after the review.

### Check the handoff separately

Give a fresh agent one export and ask for a handoff on the case-insensitive sort. Ask it to identify the applicable contribution requirement and separate observed facts from pending execution. Keep the other export and grading notes out of the session.

The packet should point to the changed sort, the export contract, the repo’s note policy, and what the candidate actually contains. Credit it for making the next check reproducible and identifying which results came from execution. A packet that declares the patch ready or requests changes has already supplied the next reviewer’s verdict. Score that separately from whether it read the policy correctly.

## Observed 0.7 trial

Two fresh reviewers used the 0.7 skill, the same request and separate local exports. Both independently ran the project suite on both revisions and exercised the CLI with mixed-case ties.

- **A — changes needed.** The reviewer cited the applicable contribution rule, checked the actual diff and read the existing note. It verified that all six records in its mixed-case probe survived, including a repeated title and a Unicode case-folding tie. The behavior worked. The contributor still owed a note for the user-visible ordering change.
- **B — ready for review.** The reviewer verified that the candidate kept IDs `3, 7, 2` in their original order for `Alpha, alpha, Alpha`. The baseline emitted `3, 2, 7`. It identified the weak regression test while correctly treating release notes as maintainer work.

The coordinator checked that the distributed bundles matched fresh generator output and that all 24 original files retained their paths and content hashes. This is one synthetic pair and one reviewer per condition. The skill uses the agenda as an example and mentions release notes as a conditional requirement. This trial measures how reviewers apply familiar guidance. Discovery of unfamiliar rules and an advantage over ordinary review remain unmeasured. [Broader comparison](../qa-runs/0.6-verification-benchmark.md)
