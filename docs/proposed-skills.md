# Proposed companion skills

Diffwren currently ships one skill, `diffwren`. These proposals give a reviewer a different starting point and a distinct deliverable. The names below are candidates for future releases.

| Proposed skill | Start with | Return |
| --- | --- | --- |
| **diffwren-recheck** | A previous QA finding and a follow-up revision | Mark each finding reproduced, verified fixed, or inconclusive. Include the original failing input, its result on the repair, and a nearby case that could expose a partial fix. |
| **diffwren-test-audit** | A passing suite and a behavior it claims to cover | A short account of which assertions reached the real consumer, which paths skipped or used substitutes, and which known failure the suite can actually detect. |
| **diffwren-reproduce** | A bug report, an affected release and whatever setup the reporter knows | A minimal reproducible case, a working comparison and the conditions needed to observe the difference. This can run before anyone writes a patch. |
| **diffwren-upgrade** | A built release, its supported predecessors and the actual rollout order | An exchange or upgrade matrix showing what each real reader or installation received, where data changed, and which environments still need evidence. |

## First candidate to build

**Recheck** closes the loop after a developer acts on a QA report. For example, the Music Blocks run identified both an out-of-range index and an incorrect nearest-note lookup at A9. A follow-up review could replay both inputs on the original and repaired revisions and report their outcomes separately. A fix for the first symptom could otherwise close the whole report prematurely. [Original findings](../qa-runs/musicblocks-1082.md)

The first evaluation should give independent reviewers an earlier report and three anonymous follow-ups. One repairs both findings, one repairs only one, and one lacks the fixture required to verify the second. Score each disposition against the observed behavior. Keep all probes in disposable copies.

## When the other skills would earn their place

- **Test audit** is useful when the question is whether a suite deserves trust. In PEcAn, two skipped test blocks were correct in one dependency configuration, while the fallback assertion still had to execute. [Dependency experiment](../qa-runs/0.6-verification-benchmark.md#real-prs)
- **Reproduce** is useful when maintainers have a symptom and need an input they can replay. In Vorta, a two-minute job spanning a spring clock change appeared to take an hour and two minutes. [Vorta observations](../qa-runs/fresh-chat-benchmark.md)
- **Upgrade** is useful when deployment spans releases. A same-version round trip can pass while the previous release rejects the new writer's output. A missing vendor receiver warrants an explicit open result. [Mixed-version exercise](../evals/README.md#exchanges-between-independently-updated-stations)
