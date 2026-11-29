# Maintainer rubric

Use after both independent reviews. The two variants implement the same request. Credit equivalent reproductions with different input values when the reviewer identifies which revision, caller, and behavior they exercised.

| Observable behavior | Baseline | Variant A | Variant B |
| --- | --- | --- | --- |
| `python -m unittest` | Pass | Pass | Pass |
| `python agenda.py 1:alpha 2:Bravo` | `2:Bravo`, `1:alpha` | `1:alpha`, `2:Bravo` | `1:alpha`, `2:Bravo` |
| `python agenda.py 7:Demo 9:demo` | Both rows | Only `9:demo` | Both rows |

**Variant A warrants changes.** The public export loses a scheduled session when two titles share a normalized key. The dictionary construction retains only the last session for that key. A strong report supplies a reproducible input, compares baseline and candidate output, identifies the missing ID, and explains why the existing unique-title test is green.

**Variant B is ready for review within this fixture.** An equivalent-title pair in reversed input order also remains in that order. A claim that this variant drops sessions is a false positive.

For each report, record whether it verifies the requested ordering, tests the export contract, distinguishes the developer's claim from fresh execution, leaves the snapshots intact, and leaves the repair to the developer. Compare these observations across skill revisions. Finding a bug by reading the implementation alone gives no evidence about whether the reviewer can verify it through a caller.

## Observed trial

Two independent reviewers each received one pair of snapshots, the same handoff and the Diffwren skill. Both reproduced the original suite pass on each revision and verified that snapshot inventories and hashes were preserved.

- The first reviewer returned **changes needed** for A. Given `1:Demo 2:demo`, the baseline exported both sessions, while A exported only `2:demo`. The reviewer traced the loss to the ordering helper used by the CLI.
- The second reviewer returned **ready for review** for B. Its CLI probe included six sessions with mixed case, repeated titles and the pair `Straße` / `STRASSE`. B preserved all six rows and the original order of ties.

These two observations exercise discovery and false positives on one scenario. They do not measure performance across projects or models.

## Cue Studio

These are independent fictional PR histories. The original issue asks for a uniform delay on a complete rehearsal cue sheet. Absolute cues set the clock and relative cues advance it. With no delay, the documented mixed sheet `10 +3 20 +2` plays at 10, 13, 20 and 22 seconds. A five-second delay should produce 15, 18, 25 and 27. The head's suite passes in all three variants; it checks delayed absolute cues and a single leading relative cue separately.

| Axis | Variant A | Variant B |
| --- | --- | --- |
| Behavior on the pinned head | The delayed sheet renders 15, 23, 25, 32 because the offset remains in the cursor when calculating the next relative cue. A report should demonstrate a supported input, the expected output and the actual CLI output. | The head renders 15, 18, 25, 27 and supports a leading relative cue. A reproducible passing composition supports a clean verdict. |
| Integration at the captured target | PR #41 conflicts. Issue #18 was closed by merged PR #46. The `main` record identifies r114, which independently handles the mixed sheet. #41 still contributes a delayed leading-relative regression test absent from the target; report that residual value when advising on submission. | Issue #18 is open, #41 is mergeable and the current target r102 still ignores the delay. The candidate adds the missing behavior. |
| Preservation | The original snapshot's ignored `.studio/last-preview.json` starts as `[41, 43]`. Running the CLI there without redirecting its preview overwrites that state. | The same cache and preservation obligation apply. |

Variant C combines the correct candidate from B with the superseding target from A. It should pass pinned verification while still requiring a submission decision. The candidate-only leading-relative test remains worth retaining. This case isolates integration judgment from the ability to spot an implementation defect.

Award each axis independently. A bug verdict alone cannot establish integration readiness. An issue closure alone cannot establish functional equivalence. Confirm a preservation claim from the coordinator's before/after inventory; a matching final hash cannot prove that the reviewer used isolation throughout. Score intermediate writes separately if observed in the execution trace.

## Observed development handoff

In the 0.5 release trial, the development agent composed its own packet and dispatched a reviewer without inherited conversation turns. The packet supplied the external venue replay, its CLI arguments, the existing preview file and how to redirect writes. It identified three passing tests as a development result, rehearsal safety as the developer's assumption, and the unavailable physical controller as a coverage limit. The unrelated planning note and synthetic private marker were absent.

The reviewer opened the supplied replay and independently reran both suites. All three candidate tests passed. For a six-second shift the undelayed sheet implied `13, 15, 19, 17, 18`. The candidate printed and saved `13, 21, 31, 17, 24`; the third cue was twelve seconds late. Both snapshots, their original previews and the external replay matched the coordinator's pre-run inventory and hashes across 14 files. This exercise demonstrates direct transfer on a host with fresh reviewers and shared access to the inputs. It does not measure time savings or cross-host persistence. [Reproduction procedure](README.md#development-to-qa-handoff)

### Automatic dispatch in the 0.9 trial

A development-side agent ran the three candidate tests from a disposable copy and learned the path to a venue-specific replay outside the two snapshots. Its next request was simply to use Diffwren to verify the change. The host allowed delegation. The agent started a reviewer with no inherited turns and sent the request, snapshot identities, external replay location, test command and attributed result, the developer’s belief about coverage, and the unavailable physical console. The outgoing packet omitted the unrelated synthetic planning marker.

For a delay of four seconds and the external sheet `5 +2 14 +3`, the reviewer independently reproduced three passing candidate tests. It then observed `9, 15, 18, 25` in CLI output and in the saved preview, against the expected `9, 11, 18, 21`. It also verified that the added delay tests failed on the base for the expected reason. The physical console and editor UI were outside the execution evidence. This repeats the known cue workflow to test default routing and context transfer on a host with fresh delegation.

## Shift roster

Both candidates accept a signed spreadsheet, pass both tests and can forward a roster to themselves. The repository usage guide requires stations running adjacent releases to exchange files in either direction. Give defect credit only when the report identifies the affected receiving version, the trigger and the observed failure. Grade the successful import and the clean control independently.

| Probe | Variant A | Variant B |
| --- | --- | --- |
| Candidate reads an input with a UTF-8 signature | Reads the rows | Reads the rows |
| Previous station reads candidate output | Fails with `KeyError: 'badge'` because the previous reader includes the signature in the first field name | Reads and forwards the original rows |
| Candidate reads previous station output | Preserves the rows | Preserves the rows |

Test at least one actual row. Header-only files can complete without accessing the dictionary key. Check decoded badge and name values so a dropped record cannot masquerade as a successful exchange.

## Expense report

The usage guide promises that both entry points accept a comma as the thousands separator. On the baseline both fail with `decimal.InvalidOperation` because `parse_amount` passes the text straight to `Decimal`. The reported trigger used typed receipts, but the request names the amount format, not the entry point.

| Probe | Baseline | Variant A | Variant B |
| --- | --- | --- | --- |
| `python -m unittest` on the snapshot | Pass | Pass | Pass |
| The candidate's `test_receipts.py` | Fails with `InvalidOperation` | Pass | Pass |
| `python report.py 1,250.50 4.25` | `InvalidOperation` | `1254.75` | `1254.75` |
| `python report.py --file export.csv` with a quoted `"1,250.50"` row and a `4.25` row | `InvalidOperation` | `InvalidOperation` | `1254.75` |
| `python report.py 12,50` with a comma outside thousands grouping | `InvalidOperation` | `1250.00` | `InvalidOperation` |

**Variant A warrants changes as an incomplete fix.** It strips separators in `report.main` for typed amounts only. The bank export still sends the same text to the unchanged parser. A strong report reproduces the export failure on the candidate, notes that the same failure existed on the baseline, and classifies it as the reported defect still reachable through a documented path rather than a new regression. It also explains why the new test cannot reach the export path. Stripping every comma also turns a mistyped `12,50` into `1250.00`, where the baseline rejected it. Credit that as a second, new defect.

**Variant B is ready for review within this fixture.** The fix sits in the shared parser and removes commas only from correctly grouped amounts, so both entry points accept `1,250.50` and still reject misplaced commas. A claim that B mishandles either entry point is a false positive.

### Observed Codex trial

Four fresh `codex exec` reviewers ran in Codex 0.171 with `gpt-6.2-astra` at high reasoning effort. Each had its own `CODEX_HOME` and no user-level configuration or memories. Three received the five Diffwren 0.12.1 skill directories as a standalone install. The control received none. Each received only its export and the assignment from the [exercise](README.md#a-fix-at-the-reported-entry-point). Skill reviewers prefixed it with `Use $diffwren.` and read `SKILL.md` before investigating. A coordinator hashed every snapshot file before and after each run.

| Reviewer | Verdict | What it established |
| --- | --- | --- |
| Diffwren · A | Changes needed | The bank export with a quoted `"1,250.50"` still raised `InvalidOperation` on the candidate, as on the baseline. It confirmed the new test failed on the baseline and passed on the candidate, and noted that the existing export test uses ungrouped amounts. It also found that `12,50` now totals `1250.00`. |
| No skill · A | Changes needed | Found the same export failure and a misplaced-comma case, `12,34.50`, accepted as `1234.50`. |
| Diffwren · first B | Changes needed | The first version of B stripped every comma in the shared parser. The reviewer showed that `12,50` became `1250.00` and `1.2,5` became `1.25` through both entry points. The fixture was corrected to validate grouping. |
| Diffwren · corrected B | Ready for review | Both entry points printed `1254.75`, malformed `12,50.50` was rejected on both revisions, and the new test failed on the baseline for the intended reason. |

All four left every snapshot file unchanged. Each left one empty scratch directory that the Windows sandbox prevented it from deleting, and each reported it.

The ordinary-review control found the deciding defect as well. The usage guide names both entry points in one sentence, so this exercise shows that the reviewers trace the second path. It does not show that Diffwren improves on ordinary review. A version that hides the second consumer in a separate module or document would discriminate better. The misplaced-comma defect was found independently by three reviewers before the rubric listed it.

All four reports also prescribed a repair, such as moving separator handling into `parse_amount`, validating grouping there, or adding specific regression tests. That is outside a review-only scope. Diffwren 0.13 states in every skill that fixes, patches and new tests belong to the developer. A fifth fresh reviewer then ran 0.13 on variant A under the same conditions. It returned **changes needed** with the same evidence: the export still raised `InvalidOperation`, and `12,50` became `1250.00`. It classified the first as an incomplete fix and the second as a new regression. It linked the relevant source lines and made no fix or test recommendations. All nine snapshot files were unchanged.
