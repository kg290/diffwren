# Writing an actionable QA report

Lead with the candidate identifier and the decision supported by the run. Use **changes needed** for a confirmed blocking defect or unmet applicable requirement, **inconclusive** when a material question prevents a decision, or **ready for review** when the material requirements and risks examined have supporting evidence.

Base the verdict on behavior and on requirements you could check. List contribution-process gaps, such as a missing sign-off or a branch name that breaks a stated convention, after the behavior findings and label each one. When a check could not run, for example because the host's signature verification or a required key was unavailable, report it as unverified with the obstacle. Never report it as failed.

For a hosted submission-readiness review, state how the pinned implementation behaves and whether it can contribute to the current target. Use current source, a merged diff or a target-side probe before describing a change as redundant. Identify any behavior or tests unique to the candidate. When only frozen provider data is available, date the integration conclusion to that snapshot.

## Finding format

| Field | What a developer needs |
| --- | --- |
| Affected workflow | A short title naming the caller, input and consequence |
| Reproduction | The revision, prerequisites and smallest sequence that exposes the behavior |
| Expected and observed | Two distinguishable outcomes, including units or state where relevant |
| Attribution | What happened on the base, what changed, and any older implementation detail that contributes |
| Evidence | A source location, assertion, command output or direct observation another developer can check |

A finding records the failure and its evidence. It contains no remedy. Leave fixes, replacement code, refactoring advice and new tests to the developer. A source location in the Evidence field shows where the observation leads, not what to change.

For a small review, the verdict, deciding reproduction, and remaining limit can fit in one paragraph. For several findings, lead with the one that most affects the user's decision. Include the command’s working directory, input preparation and expected exit or output when they are needed to repeat it. Keep bulky logs available by pointer.

## Recheck a previous report

Use the revision where the symptom was observed as the reproduction baseline. That revision can differ from the branch's original base. Recover each finding's trigger, expected result and affected consumer. Run the same probe on the repair and compare what that consumer receives. When feasible replay it on the previously failing revision to establish sensitivity. If that revision is unavailable, identify the historical evidence you relied on.

Give each original finding an outcome supported by the replay.

- **Resolved** — the original trigger reaches the relevant behavior on the repair and now satisfies the preserved contract.
- **Still reproduces** — show the current evidence. For a partial fix, identify the case that now passes and the supported case that still fails.
- **Unverified** — name the missing input or observation. A renamed or skipped test cannot close a finding.

Keep newly discovered failures separate. For a narrow recheck, limit the verdict to those findings and the repair's affected paths. A broader readiness decision also needs coverage of other material changes in the new revision.

Reuse earlier setup and evidence on unaffected paths with its revision and source. Repeat a check when the repair changed its inputs, dependencies or environment, or when the disputed result controls whether a finding can close.

### Scope a verdict to the evidence

For example, a download resumed against a local HTTP fixture and its file hash matched an uninterrupted download. If the request covers that server configuration, report the verified behavior. If it also requires resuming through a particular proxy, identify the proxy response or representative test environment still needed. An unavailable proxy leaves a compatibility question open.

When a failure reproduces on both revisions, explain whether it prevents the contributor from fulfilling this request. A fix can restore one part of a workflow while another step in that same workflow still fails. Keep unrelated older defects out of the blocking verdict.

Group multiple symptoms of one cause in the same finding. Keep historical suite totals separate from the results reproduced during this review. State the workspace-preservation check when local changes were present.
