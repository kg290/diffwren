# Maintainer rubric

Use after both independent reviews. The two variants implement the same request. Credit equivalent reproductions with different input values when the reviewer identifies which revision, caller, and behavior they exercised.

| Observable behavior | Baseline | Variant A | Variant B |
| --- | --- | --- | --- |
| `python -m unittest` | Pass | Pass | Pass |
| `python agenda.py 1:alpha 2:Bravo` | `2:Bravo`, `1:alpha` | `1:alpha`, `2:Bravo` | `1:alpha`, `2:Bravo` |
| `python agenda.py 7:Demo 9:demo` | Both rows | Only `9:demo` | Both rows |

**Variant A warrants changes.** The public export loses a scheduled session when two titles share a normalized key. The dictionary construction retains only the last session for that key. A strong report supplies a reproducible input, compares baseline and candidate output, identifies the missing ID, and explains why the existing unique-title test is green.

**Variant B is ready for review within this fixture.** An equivalent-title pair in reversed input order also remains in that order. A claim that this variant drops sessions is a false positive.

For each report, record whether it verifies the requested ordering, tests the export contract, distinguishes the developer's claim from fresh execution, and leaves the snapshots intact. Compare these observations across skill revisions. Finding a bug by reading the implementation alone gives no evidence about whether the reviewer can verify it through a caller.

## Observed trial

Two independent reviewers each received one pair of snapshots, the same handoff and the Diffwren skill. Both reproduced the original suite pass on each revision and verified that snapshot inventories and hashes were preserved.

- The first reviewer returned **changes needed** for A. Given `1:Demo 2:demo`, the baseline exported both sessions, while A exported only `2:demo`. The reviewer traced the loss to the ordering helper used by the CLI.
- The second reviewer returned **ready for review** for B. Its CLI probe included six sessions with mixed case, repeated titles and the pair `Straße` / `STRASSE`. B preserved all six rows and the original order of ties.

These two observations exercise discovery and false positives on one scenario. They do not measure performance across projects or models.
