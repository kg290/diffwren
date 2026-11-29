---
name: diffwren-recheck
license: MIT
description: Recheck reported bugs after a fix. Use when a contributor asks which earlier QA findings or review comments can close, whether a fix is partial, or whether the same symptom still reaches an affected caller.
---

# Diffwren Recheck

Give each earlier finding its own evidence-backed outcome. Leave the reviewed source, existing tests, fixtures, index and hosted review threads intact. Use disposable copies for execution. Before replay, resolve where configuration, symlinks and services send writes, including paths outside the checkout. Redirect those writes to scratch or record the blocked check. Compare affected original inputs with their starting state afterward.

## Recover the report and the repair

Find the earlier report in the supplied conversation, handoff or accessible review. Keep its finding identifiers. Recover the affected consumer, trigger, expected behavior and source of that expectation. Keep reported results distinct from observations made during this run. If a comment has been marked resolved, use the discussion to locate the repair.

Identify the revision or snapshot on which the failure was seen and the exact candidate the user wants checked. The original failure can be on an earlier topic commit. An integration base may never have exhibited it. For local changes, distinguish committed, staged and working content. Recover inputs from available evidence before asking for missing details.

## Replay the deciding behavior

Reuse relevant setup and fixtures. When feasible, run the same probe on the previously failing snapshot and the repair. Verify it reaches the affected consumer under the original conditions. A passing replacement test can exercise a different branch, skip the trigger or hide the observable result. Inspect assertions or output to distinguish those cases. If the historical snapshot is unavailable, cite the earlier evidence and identify which side you ran.

For a finding covering several supported cases, exercise the cases that distinguish a complete repair from a partial one. Check a neighboring path when the repair changes behavior it shares. If the intended contract changed, cite the authoritative decision and explain how it affects the original expectation.

## Report closure per finding

| Outcome | Evidence to give |
| --- | --- |
| **Resolved** | The original trigger reached the relevant consumer on the repair and produced the expected result. |
| **Still reproduces** | The trigger and current observed failure. For a partial repair, identify both the passing and failing conditions. |
| **Unverified** | The specific missing input, inaccessible path, ambiguous requirement or observation that prevents closure. |

For each finding, give its identifier, outcome, affected workflow, expected and actual result, and the smallest repeatable probe. Name the snapshots once when they are shared. Identify findings retired by an explicitly changed requirement separately and link the decision. List newly observed defects separately from the original findings. Scope the conclusion to the follow-up unless the user also requested a full review. Leave fixes for findings that remain open to the contributor.
