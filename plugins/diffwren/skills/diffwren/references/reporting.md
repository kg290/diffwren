# Writing an actionable QA report

Lead with the candidate identifier and the decision supported by the run. Use **changes needed** for a confirmed blocking defect or unmet upstream requirement, **inconclusive** when a material question prevents a decision, or **ready for review** when the material requirements and risks examined have supporting evidence.

For a hosted submission-readiness review, state how the pinned implementation behaves and whether it can contribute to the current target. Use current source, a merged diff or a target-side probe before describing a change as redundant. Identify any behavior or tests unique to the candidate. When only frozen provider data is available, date the integration conclusion to that snapshot.

## Finding format

| Field | What a developer needs |
| --- | --- |
| Affected workflow | A short title naming the caller, input and consequence |
| Reproduction | The revision, prerequisites and smallest sequence that exposes the behavior |
| Expected and observed | Two distinguishable outcomes, including units or state where relevant |
| Attribution | What happened on the base, what changed, and any older implementation detail that contributes |
| Evidence | A source location, assertion, command output or direct observation another developer can check |

### Example of a verified fix

**The roster command now accepts a signed spreadsheet.** With a UTF-8 signature before the CSV header and one row containing badge `007` and name `Zoë`, the baseline exits with `KeyError: 'badge'`. The candidate reads the same file and exports both values intact. This establishes that the changed importer accepts the spreadsheet. The shift roster README also defines which station releases must exchange the export.

### A clean run and a blocked run

For a clean run, identify the positive evidence and its limits. For example, “Both tested station releases read each other's output and preserved the badge and name. The candidate also accepted the signed spreadsheet.”

For a blocked run, name the unanswered question and the evidence needed. For example, “The candidate read the signed spreadsheet. Only that station version was available. A previous-release binary or snapshot would let us verify the exchange the roster guide requires.” A missing fixture alone does not establish data loss.

When a failure reproduces on both revisions, explain whether it prevents the contributor from fulfilling this request. A fix can restore one part of a workflow while another step in that same workflow still fails. Keep unrelated older defects out of the blocking verdict.

Group multiple symptoms of one cause in the same finding. Keep historical suite totals separate from the results reproduced during this review. State the workspace-preservation check when local changes were present.
