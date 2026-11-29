---
name: diffwren-test-audit
license: MIT
description: Audit whether existing tests would catch a named regression or protect a specific behavior. Use when a contributor asks what a green suite proves, which assertion catches the original bug, or which affected caller the tests miss.
---

# Diffwren Test Audit

Identify the test, input and failure that distinguish working behavior from the regression. Scope each conclusion to the tests and behavior you actually exercised.

1. **Choose the claim.** Pin the test revision and the implementations being compared, including relevant local edits. Use the report, requirement or consumer contract to identify the expected result and the observable failure. Read the test from setup through its assertions. Trace what it invokes, what it substitutes, and which input, caller or configuration could change the outcome.
2. **Hold the test fixed.** Use disposable copies of the actual inputs, with imports, build outputs and writable data isolated from the original checkout and external services. Run the selected test on the reported faulty and working snapshots using the same test body, fixtures, runner and options. For a newly added test, carry it and its required test helpers into the unfixed copy. Verify the runner collected and executed it. If the faulty revision is unavailable, use a recorded failing artifact when it exercises the same caller. Identify what you could establish with that artifact and what still needs the historical implementation.
3. **Explain the result.** For a test that passes on the working version and fails on the faulty one, identify the deciding assertion or the product exception that prevents the assertion from running. Match its input and symptom to the reported defect. A skip, incompatible harness, unrelated failure or unstable control leaves detection inconclusive. If the test passes on both, independently demonstrate the faulty behavior through the affected caller before claiming the test misses it. For a suspected gap behind a mock or a missing integration, exercise that consumer when feasible.

Report each material behavior as **caught**, **missed** or **inconclusive**, with the test name, revisions, replay command and observed outcomes. Distinguish evidence from the existing suite from any extra probe you used to expose a gap. Name the consumer and consequence of a miss, or the unavailable control needed to settle an open question. Preserve the target's source, tests, fixtures and local changes throughout. Leave fixes and new or rewritten tests to the contributor.
