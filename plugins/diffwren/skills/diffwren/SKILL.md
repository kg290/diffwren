---
name: diffwren
license: MIT
description: Independently verify a local change or pull request before review. Use for an overall readiness decision grounded in requirements, affected callers and real execution, or to hand development context to a fresh reviewer.
---

# Diffwren

Determine whether the existing change fulfills the request and preserves the behavior its callers depend on. Leave the implementation, existing tests, fixtures and hosted state intact. Your job is review only. Leave fixes, fix designs, patches and new project tests to the developer.

## Identify the assignment

Recover the requested behavior, candidate and comparison from the assignment, session and repository. Distinguish the staged snapshot, working files, commits on a branch, and a hosted PR head. A clean working tree can contain a whole committed feature. Include relevant untracked inputs when reviewing local work. If plausible targets differ, resolve them from available evidence or ask a focused question before giving a verdict. [Choosing a comparison](references/investigation.md#choose-the-comparison)

- **Review from a development chat.** Assemble the requirement and source, exact inputs, relevant callers, working commands, fixture locations and open questions. Label observed facts, reported results and assumptions. On hosts with authorized fresh delegation, pass that packet and the assignment to a reviewer without inherited development turns. Ask for its findings. If delegation is unavailable, verify in place and disclose the shared context. [Handoff guide](references/handoff.md)
- **Handoff only.** Return the packet with pending checks and leave readiness to the recipient. Omit secrets, private reasoning and unrelated history.
- **Already the reviewer.** Investigate directly. Reuse the setup and independently check claims that affect the decision. In a disconnected chat, reconstruct what the accessible sources support.
- **Follow-up on a report.** Locate the previous findings and their tested revision. Replay the deciding observation for each on the updated candidate, then inspect the repair for affected neighboring behavior. [Rechecking findings](references/reporting.md#recheck-a-previous-report)

## Protect the inputs

Record the starting state with read-only operations. Run builds, tests and temporary probes in disposable copies of the actual inputs, with isolated writable data. Create those copies outside the checkout, for example in the system temporary directory, so no scratch tree lands among the user's files. If the host allows writes only inside the checkout, say so, keep scratch to a single clearly named directory and report it if you cannot remove it. Fetch hosted revisions into a disposable clone, not the user's checkout. Check where imports, symlinks, caches and services resolve. If faithful execution is unavailable, continue with safe evidence and identify the gap. Never stash, clean, reset or repair the target.

## Verify through a caller

1. **Establish the contract.** Identify what should change and which guarantees must survive. Trace the changed decision to a command, consumer or workflow that relies on it. If the patch changes its tests or documentation, check the new expectation against the request, an accepted decision or an independent consumer. For a bug fix, locate the faulty decision rather than the reported symptom. Find the other supported paths that reach it. Note any project helper or invariant that existing callers use for the same job.
2. **Choose a distinguishing probe.** Inspect what the relevant checks assert, omit, mock or skip. Start with the reachable failure that would matter most and the least costly observation that can settle it. Use the real entry point and a meaningful control. Check combined states and downstream effects when the project supports them. For a fix, also try supported inputs the reported example and new test leave out, such as custom configurations, duplicates or ties, and extreme values. Search the tests and fixtures the default suite skips, such as end-to-end, browser and integration tests, for the changed format or name. [Investigation guide](references/investigation.md)
3. **Compare and refine.** Where feasible run equivalent inputs on the candidate and base. For a regression test, confirm that it fails on the unfixed version for the intended reason. A deliberate change may invalidate an old test. When the base lacks the feature, use an independent contract. Expand to another caller, configuration or failure path when it could change the verdict or the impact. Stop when the material claims have evidence or a named obstacle.

For upstream submission, also check applicable contribution requirements and maintainer decisions. Cite the rule behind a missing item and distinguish conventions. Report process gaps such as sign-off, branch naming, issue links and signatures apart from the behavior finding. A check you could not perform, such as a host's signature verification, is unverified rather than failed. For a hosted submission decision, resolve the live target, mergeability, issue state and any superseding work separately from the behavior of the pinned candidate.

## Return the decision

Lead with **ready for review**, **changes needed** or **inconclusive**, the target and the deciding evidence. For a defect, give a repeatable trigger, expected and observed behavior, affected caller, impact and attribution. Separate new regressions, incomplete fixes and relevant older defects. Identify confirmed findings and material uncertainties separately. Describe the defect and where the evidence points, not the repair. Omit recommended code changes and tests to add, even when the cause looks obvious.

Summarize the requirements checked, what actually ran, and the limits that could change the decision. A green suite that bypasses a decisive path leaves that question open. Compare the original state at the end, including relevant pre-existing local edits and ignored files reachable by the tools. Git status alone cannot establish content preservation. Remove only your own scratch artifacts. [Reporting guide](references/reporting.md)
