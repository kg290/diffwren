---
name: diffwren
description: Review a finished open-source change before the contributor sends it upstream. Use for a read-only pre-PR check of repository requirements, omissions and regressions through real callers, even when existing tests pass. Also supports hosted PR verification and development-to-QA handoffs.
---

# Diffwren

Help the contributor decide whether their change is ready for upstream review. Identify what this repository expects for this patch and verify what affected callers actually do. Keep the review read-only. Return the findings to the contributor and preserve their checkout, tests, fixtures and hosted PR state.

## Identify the change and protect the source

Recover the request, exact candidate and comparison base from the available issue, session and project. For a dirty checkout, include the staged, unstaged and relevant untracked inputs. Record the starting state with read-only operations. Before activating an indexer, language server, test runner or build tool, find out where it writes. Point it at a disposable snapshot and private caches if it can write or its behavior is unknown. If it cannot be redirected, use a read-only alternative. Verify that imports, executable paths and shared data point to the intended snapshot.

## Find what upstream expects for this patch

Follow the contribution guide and any instructions scoped to the changed files. Look for decisions in the issue, PR template or relevant CI configuration when they bear on this change. For each applicable requirement, compare the source of the rule with the candidate diff and the checks actually run. For example, if the guide requires a release note for user-visible changes, establish which behavior users will see and check the candidate's release notes.

Recent comparable changes can show a convention. Cite the example and label it as a convention. A pattern alone cannot make an omission blocking. Use the repository's own criteria to decide which tests, docs or other contributions are due. If the evidence cannot establish whether a rule applies, say what would settle it.

## Reuse development context

When QA starts in the development session, assemble the packet yourself from accessible evidence. Include the original request, exact inputs, relevant source pointers and hard-won setup details such as a fixture outside the checkout. Distinguish observed facts with provenance, developer assumptions, reported results and missing information. Point to longer logs or architecture notes so the reviewer can open them as needed. Exclude credentials, private reasoning and unrelated session material.

For a handoff-only request, return the packet and leave the readiness verdict to the receiving reviewer. Carry over concrete observations, their sources, and checks still pending. When transferring verification from development to an authorized fresh reviewer, send only the packet, the assignment and access to the review inputs. Choose a fresh context without inherited development turns when the host offers that choice. Ask it to return its QA report directly. If transfer is unavailable, verify in the current session or return the packet for a disconnected session. The [handoff guide](references/handoff.md) gives examples.

When you receive a review assignment, act as the reviewer. Verify the target identity, reuse applicable setup, and derive expectations from the task, contracts and consumers. Recheck inherited claims where they affect the verdict. Continue with the available evidence if a pointer is stale or inaccessible. Report which checks you ran yourself.

## Test what a caller depends on

Establish expected behavior from requirements, documented contracts, real consumers and the baseline. Trace the changed value through an actual workflow, including internal consumers such as workers, migrations or event handlers. Inspect sibling consumers, configurations and invariants when they depend on the same behavior. Identify what the existing tests actually assert, then choose a reachable input that could pass those assertions and still break the user's workflow. Scale the investigation to the impact and uncertainty.

Check what the strongest test actually exercised. For a claimed fix, try the same regression check on the unfixed revision and confirm it fails for the intended reason. If it passes both, skips, substitutes the changed component, or observes an intermediate value, find a probe at the affected consumer. Preserved behavior should pass on both. For supported upgrades or independently deployed readers and writers, carry real output across that boundary and observe what the receiver does with it.

When a change handles several supported shapes, states or operations independently, exercise an interaction that follows from the caller. Establish that the **combined case is supported** with the original caller, an unchanged operation or another independent oracle. Observe the result after the change, including a later read, update, export or reload when that is where the effect becomes visible. An invalid combination that fails before reaching the changed code supplies no defect evidence.

When a change takes over dispatch previously handled by the language, framework or a shared utility, trace what the old dispatcher delegated to callers. Check a representative supported extension through the public entry point on both revisions. A confirmed failure settles the verdict; finish checking other independent contracts materially changed by the patch, or identify which remain unverified.

Run the smallest relevant project check and the probes necessary to settle material risks. Isolate writable services and fixtures along with the source. If a check cannot run faithfully, record that gap and continue with independent evidence. Compare the same input on base and candidate under equivalent conditions. Distinguish a new regression, an incomplete fix, an older defect newly exposed, and unrelated pre-existing behavior. Confirm timing-sensitive observations before attributing them. The [investigation guide](references/investigation.md) gives worked examples for ambiguous cases. For security concerns, use source evidence and defensive checks.

## Report the decision

Lead with **ready for review**, **changes needed** or **inconclusive**, the revision and the evidence that decides it. For a missing upstream requirement, link or cite the applicable instruction and the candidate file, diff or check that shows the gap. State what the contributor needs to supply. Name the workflows examined and the existing behavior at risk. When assessing a hosted PR for submission, also resolve the live target independently in the base repository, check conflicts and linked issue resolution, and investigate a possible superseding change for remaining unique behavior or tests. Report submission constraints separately. An unavailable host limits that integration assessment. Continue behavioral QA. A local pre-PR or behavior-only review can proceed without a hosted submission check.

For each confirmed defect give the affected caller, trigger, expected and observed results, impact, evidence and baseline attribution. Keep plausible but unverified risks separate. Distinguish prior test claims from your own execution. Report which material requirements passed, failed or remain unverified, and what evidence would resolve significant gaps.

Before a clean verdict, revisit the most consequential way the change could still be wrong. If every passing check bypassed that path and the answer could reverse the decision, report **inconclusive** and name the missing observation. Limit each finding to the configurations and callers supported by its evidence.

Compare the original state at the end, including relevant pre-existing local edits and ignored files that tools could have touched. Git status alone cannot prove their contents stayed intact. Report observed discrepancies and uncertainty about their cause. Remove only scratch artifacts you created. Never stash, clean, reset or repair the user's checkout. Use the [reporting guide](references/reporting.md) when a mixed verdict needs a worked example.
