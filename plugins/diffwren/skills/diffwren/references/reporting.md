# Writing an actionable QA report

Lead with the candidate identifier and the decision supported by the run. Use **changes needed** for a confirmed blocking defect, **inconclusive** when a material question prevents a decision, or **ready for review** when the material requirements and risks examined have supporting evidence.

For a submission-readiness review, state how the pinned implementation behaves and whether it can contribute to the current target. For example, “The pinned change fixes pagination. Submission needs attention because the target now implements the same fix and the PR conflicts. The candidate adds a distinct end-of-stream test.” Use current source, a merged diff or a target-side probe before describing a change as redundant. When only frozen provider data is available, date the integration conclusion to that snapshot.

## Finding format

| Field | What a developer needs |
| --- | --- |
| Affected workflow | A short title naming the caller, input and consequence |
| Reproduction | The revision, prerequisites and smallest sequence that exposes the behavior |
| Expected and observed | Two distinguishable outcomes, including units or state where relevant |
| Attribution | What happened on the base, what changed, and any older implementation detail that contributes |
| Evidence | A source location, assertion, command output or direct observation another developer can check |

### Example finding

**Numeric pitch 97 is labeled C♯8 but plays C8.** On the reviewed Music Blocks candidate, a default pitch table has 97 entries. Calling `setPitch(97)` records pitch index 97 even though the last valid index is 96. The frequency lookup clamps to C8 at approximately 4186 Hz. The baseline interpreted 97 as a frequency and resolved it to approximately 98 Hz. One call exposes the disagreement without needing browser audio.

### A clean run and a blocked run

For a clean run, identify the positive evidence and its limits. For example, “Case-insensitive search returned both matching rows, and the export preserved their order on the tested CLI. The fixture covers persisted and newly added rows.”

For a blocked run, name the unanswered question and the evidence needed. For example, “The candidate builds and reads a newly created catalog. The upgrade fixture is unavailable, so compatibility with the previous on-disk format remains unverified.” A missing fixture alone does not establish data loss.

Separate the origin of a failure from its effect on the request. If a supported setting already mislabeled grid columns on the base, a change that restores missing links can still place them under the wrong heading. Report both the successful fix and the affected setting. Decide whether that setting prevents acceptance using the actual requirement. Keep unrelated older defects out of the blocking verdict.

Group multiple symptoms of one cause in the same finding. Keep historical suite totals separate from the results reproduced during this review. State the workspace-preservation check when local changes were present.
