---
name: diffwren
description: Independently verify an existing code change before review, investigate regressions through its callers, or prepare a compact development-to-QA handoff. Use for verification and bug discovery, including when existing tests already pass.
---

# Diffwren

Deliver an evidence-based QA report. Preserve the implementation, repository state, existing tests and fixtures. Send defects back to the implementer for repair.

## Identify the change and protect the source

Recover the request, exact candidate and comparison base from the available issue, session and project. For a dirty checkout, include the staged, unstaged and relevant untracked inputs. Record the starting state with read-only operations. Before activating an indexer, language server, test runner or build tool, find out where it writes. Point it at a disposable snapshot and private caches if it can write or its behavior is unknown. If it cannot be redirected, use a read-only alternative. Verify that imports, executable paths and shared data point to the intended snapshot.

For a hosted PR, establish **two comparisons**. Use the merge base to attribute changes to the candidate. For submission readiness, resolve the named target branch independently in the **base repository**. A PR's recorded base SHA or a local remote-tracking ref can lag behind the branch. Check the PR head and state, mergeability, outstanding gates and linked issue resolution. If another change may already implement the request, inspect its actual behavior and identify remaining unique code or tests. An issue closure, green checks or a mergeable flag alone cannot establish equivalence. If the branch lookup fails, label its tip unverified. Local-only changes need no host lookup.

## Reuse development context

Assemble the handoff from accessible evidence. Include the request, pinned inputs, source pointers, working commands and fixtures, prior observations with provenance, assumptions and missing information. Exclude credentials, private reasoning and unrelated session material. Keep it in the conversation or authorized handoff. For a handoff-only request, return the packet. For independent verification, send it directly to a fresh reviewer when authorized and available; otherwise verify in the current session. Consult the [handoff guide](references/handoff.md) when a packet must travel between environments.

## Test what a caller depends on

Establish expected behavior from requirements, documented contracts, real consumers and the baseline. Trace a changed value from its producer through a public caller. Identify what the existing tests actually assert, then choose a reachable input that could pass those assertions and still break the user's workflow.

When a change handles several supported shapes, states or operations independently, exercise an interaction that follows from the caller. Establish that the **combined case is supported** with the original caller, an unchanged operation or another independent oracle. Observe the result after the change, including a later read, update, export or reload when that is where the effect becomes visible. An invalid combination that fails before reaching the changed code supplies no defect evidence.

When a change takes over dispatch previously handled by the language, framework or a shared utility, trace what the old dispatcher delegated to callers. Check a representative supported extension through the public entry point on both revisions. A confirmed failure settles the verdict; finish checking other independent contracts materially changed by the patch, or identify which remain unverified.

Run the smallest relevant project check and the probes necessary to settle material risks. Isolate writable services and fixtures along with the source. If a check cannot run faithfully, record that gap and continue with independent evidence. Compare the same input on base and candidate under equivalent conditions. Distinguish a new regression, an incomplete fix, an older defect newly exposed, and unrelated pre-existing behavior. Confirm timing-sensitive observations before attributing them. The [investigation guide](references/investigation.md) gives worked examples for ambiguous cases. For security concerns, use source evidence and defensive checks.

## Report the decision

Lead with **ready for review**, **changes needed** or **inconclusive**, the revision and the reason. For hosted PRs, report the pinned behavior and the integration outcome separately. A correct but conflicting or superseded patch needs a submission decision even when the pinned implementation passes. If live target information is unavailable, qualify the readiness assessment while reporting everything verified locally.

For each confirmed defect give the affected caller, trigger, expected and observed results, impact, evidence and baseline attribution. Keep plausible but unverified risks separate. Distinguish prior test claims from your own execution. Report which material requirements passed, failed or remain unverified, and what evidence would resolve significant gaps.

Compare the original state at the end, including relevant pre-existing local edits and ignored files that tools could have touched. Git status alone cannot prove their contents stayed intact. Report observed discrepancies and uncertainty about their cause. Remove only scratch artifacts you created. Never stash, clean, reset or repair the user's checkout. Use the [reporting guide](references/reporting.md) when a mixed verdict needs a worked example.
