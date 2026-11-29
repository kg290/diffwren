# Writing an actionable QA report

Lead with the candidate identifier and the decision supported by the run. Use **changes needed** for a confirmed blocking defect or unmet applicable requirement, **inconclusive** when a material question prevents a decision, or **ready for review** when the material requirements and risks examined have supporting evidence.

For a hosted submission-readiness review, state how the pinned implementation behaves and whether it can contribute to the current target. Use current source, a merged diff or a target-side probe before describing a change as redundant. Identify any behavior or tests unique to the candidate. When only frozen provider data is available, date the integration conclusion to that snapshot.

## Finding format

| Field | What a developer needs |
| --- | --- |
| Affected workflow | A short title naming the caller, input and consequence |
| Reproduction | The revision, prerequisites and smallest sequence that exposes the behavior |
| Expected and observed | Two distinguishable outcomes, including units or state where relevant |
| Attribution | What happened on the base, what changed, and any older implementation detail that contributes |
| Evidence | A source location, assertion, command output or direct observation another developer can check |

### Scope a verdict to the evidence

For example, a download resumed against a local HTTP fixture and its file hash matched an uninterrupted download. If the request covers that server configuration, report the verified behavior. If it also requires resuming through a particular proxy, identify the proxy response or representative test environment still needed. An unavailable proxy leaves a compatibility question open.

When a failure reproduces on both revisions, explain whether it prevents the contributor from fulfilling this request. A fix can restore one part of a workflow while another step in that same workflow still fails. Keep unrelated older defects out of the blocking verdict.

Group multiple symptoms of one cause in the same finding. Keep historical suite totals separate from the results reproduced during this review. State the workspace-preservation check when local changes were present.
