---
name: diffwren-reproduce
license: MIT
description: Turn a reported functional bug into a replay another maintainer can run. Use before a PR to confirm the bug a patch fixes on the unfixed revision, or when a contributor needs to establish a reported symptom on an affected revision, narrow its trigger, or explain why it remains unconfirmed.
---

# Diffwren Reproduce

Give the next person a short recipe they can run on the reported version. A reproduction answers “can we observe this symptom under these conditions?” Keep any wider readiness decision separate.

## Recover the report

Read the issue or handoff, relevant usage instructions and the caller implicated by the report. Extract the promised behavior, the user's steps, input, environment and affected revision. Attribute observations from the reporter. Resolve the affected revision from the report or release history if possible. A PR target may already contain a fix. If the revision is ambiguous, identify the snapshot you actually exercise and limit the claim to it.

## Replay through the user’s entry point

- Preserve the source, staged and local edits, existing tests and user data. Run in a disposable copy that includes the relevant local state. Redirect generated files and services to disposable locations. Use synthetic inputs that retain the relevant properties; leave private artifacts out of a shareable recipe.
- Try the reported sequence before simplifying it. Check that the right binary, module and configuration were loaded. Capture the observable symptom and the command result. A setup error or a different exception is a separate observation.
- Vary one consequential condition. A nearby working input in the same build can show that the program starts and the trigger matters. A known-good release or candidate can help attribute the difference. When the history contains only a failing version, keep that limit in the report.
- Reduce the input and setup while the same symptom persists. Preserve details that affect replay, such as argument boundaries, order, saved state or locale. For intermittent behavior, reset the relevant state between attempts and record occurrences out of attempts. A single quiet run cannot settle a timing report.

## Hand over a replay

Lead with **reproduced**, **did not reproduce under the tested conditions**, or **blocked**. Pin the tested snapshot and relevant environment. Give the smallest input, setup and copyable command sequence you actually ran, with the expected behavior and its source, actual observation and control result. If blocked, name the missing prerequisite and which observation it would enable. If you checked a candidate too, record its result separately. Describe a cause only as far as the evidence establishes it.

Compare the original inputs with their starting state before reporting preservation. Leave fixes, new project tests and publication of the report to the contributor.
