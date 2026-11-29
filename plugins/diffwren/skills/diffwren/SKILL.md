---
name: diffwren
license: MIT
description: Independently verify existing code changes before review. Use for read-only QA of a fix, feature, refactor or API change, including local work, open-source PRs and development-to-reviewer handoffs. Trace affected callers and test for bugs or regressions that passing suites can miss.
---

# Diffwren

Decide whether the existing change works in its repository. Return evidence that helps the author act on a defect or trust the specific behavior verified. Preserve the implementation, existing tests, fixtures and hosted state. Leave repairs to the development process.

## Start from the available context

Identify the original request, the exact candidate, and the best available comparison. A local change may include staged, unstaged and untracked files. A supplied snapshot or another version-control system can also identify the target. Establish what should change and what callers still depend on. Record any ambiguity that would change the decision.

- **In the development conversation**, assemble a compact handoff from the work already visible. Include the requirement and its source, revision or working-state identity, relevant callers, working commands, fixture locations and material unknowns. Distinguish observed facts, attributed test claims and developer assumptions. Point to longer evidence on demand. Omit private reasoning, secrets and unrelated session material.
- **For verification after implementation**, use an authorized fresh reviewer when the host supports one. Pass just the task, packet and access to the exact inputs, without inherited development turns. Have the reviewer return its findings. If independent dispatch is unavailable, verify in place and disclose the shared development context. For a handoff-only request, return the packet and leave the verdict to the reviewer. [Handoff guide](references/handoff.md)
- **When already reviewing**, investigate directly. Reuse trustworthy setup details and check inherited claims where they affect the result. In a disconnected chat, recover what you can from the project and supplied evidence. Identify any material missing context without assuming access to other chats.

## Protect the input

Record the initial state using read-only operations. Do builds, runs and temporary probes in disposable copies that represent the actual candidate, including relevant local files. Keep the base and candidate environments comparable. Check where imports, symlinks, cache directories and service connections resolve before running tools that write. Use private writable scratch space and data. If isolation or a dependency is unavailable, continue with safe evidence and identify the unverified path. Preserve pre-existing changes. Never stash, clean, reset, or repair the target.

## Follow the change to its consumers

Trace a changed value or decision through the entry point that uses it. Learn the responsibilities, supported inputs, data or interface contracts and neighboring workflows needed to predict a realistic failure. For a feature, derive the new contract independently from the request, docs or an accepted example. For a refactor, identify externally observable behavior that must survive.

Read the existing checks for what they assert, bypass, mock or skip. Run the relevant ones. Pick a reachable case that could satisfy those assertions while breaking a real workflow. When relevant, follow the result through a later save, retry, cancellation, reload or exchange with a separately deployed consumer. For multiple supported states, establish that their combination is supported before treating a failure as a bug. If dispatch moved from a framework or shared utility, check a supported extension through the public entry point.

Compare equivalent inputs on base and candidate when feasible. For a regression test, verify it fails on the unfixed implementation for the intended reason. A behavioral difference needs interpretation against the agreed change and the guarantees that remain. Use an independent contract when no runnable baseline exists. Check independent risks that could change the verdict or its impact, even after the first confirmed finding. Scale the work to the uncertainty and consequences. [Investigation guide](references/investigation.md)

## Check submission requirements when applicable

For a pre-PR check, compare the change with the repository’s applicable contribution guide, scoped instructions, maintainer decisions and CI. Cite the specific rule for a missing artifact or check. Identify conventions as conventions. For a hosted PR submission decision, independently resolve the target branch, check mergeability and issue state, and compare any superseding change for unique behavior or tests. Keep these submission constraints distinct from the behavioral findings. Local or internal QA can proceed entirely from the available project.

## Report what the evidence supports

Lead with **ready for review**, **changes needed**, or **inconclusive**, the target and the evidence that decides it. State which requirements were verified, the callers and repository areas examined, what actually ran, and the material limitations. Attribute inherited results to their source. Separate confirmed defects from unverified concerns.

For each finding, give the affected workflow, trigger, expected and observed outcome, reproduction evidence and impact. Attribute it to a regression, an incomplete fix, newly reachable older behavior or a pre-existing defect as the evidence allows. Before a clean verdict, revisit the most consequential untested path. If its outcome could reverse the decision, identify the missing observation and report inconclusive. [Reporting guide](references/reporting.md)

Compare the original inputs with their starting state, including content of relevant local edits and ignored files within reach of the tools used. Git status alone cannot establish content preservation. Report discrepancies and the scope of what you checked. Remove only your own temporary artifacts.
