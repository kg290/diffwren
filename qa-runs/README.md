<img align="right" src="../docs/assets/diffwren-mark.png" width="72" height="72" alt="Diffwren wren mark">

# Diffwren field reports

These are Diffwren’s independent review records. The compact [pre-PR exercise](../evals/pre-pr.md) uses a repository fixture maintained here. Historical field reports identify external projects and link their public issues, PRs and revisions so readers can check the observations. Those projects have their own maintainers. Inclusion records the subject of a review and implies no upstream endorsement.

| Read this report | Question it answers | Observation worth checking |
| --- | --- | --- |
| [Codex benchmark · two models, three effort levels](0.13-codex-benchmark.md) | Across 36 fresh reviews of real repositories, does Diffwren change what Codex finds? | Both arms caught both seeded regressions every time. Diffwren found an unplanned edge case in 5 of 6 runs against 2 of 6 without it, and never prescribed a fix, against 15 of 18 reports without it. It took about 1.4 times as long. |
| [Codex trial · a fix at the reported entry point](../evals/rubric.md#observed-codex-trial) | Does a reviewer check every documented path to the faulty code, and does it stay review-only? | Diffwren and an ordinary-review control both found that the bank export still failed after a fix for typed receipts. A Diffwren reviewer also exposed a flaw in the fixture's clean control. Under 0.13 the same finding came with no fix advice. |
| [Companion skill trials](../evals/companions.md) | Can each focused skill answer one contributor question? | One roster defect appeared two ways. Test Audit showed the new test fails on the baseline. Upgrade showed the new station's output breaks the previous reader. Recheck closed one of two findings. |
| [Local working-tree trial](../evals/local-change.md#observed-09-trial) | Can a reviewer distinguish an intended incompatibility from a regression without a PR or remote? | Two fresh reviewers found the broken saved-job path and cleared the working control. Both identified the staged, unstaged and untracked parts of their candidate. |
| [Fresh chat · closing a background flowgraph](qt-tab-close.md) | What did the skill find beyond ten passing Qt tests and an ordinary review? | Saving and undoing a real edit leaves the tab marked saved. Closing it can lose the edit. A post-review replication on both revisions established its origin. |
| [Case study · an out-of-range lookup](musicblocks-1082.md) | What can an independent reviewer find after the relevant suite passes? | All 172 focused tests passed. At the first integer past a table, the displayed note and playback frequency disagreed. The report identifies the upstream PR and includes the handoff and baseline result. |
| [Fresh-chat benchmark · three open PRs](fresh-chat-benchmark.md) | What does a fresh chat recover from a PR and an existing checkout? | Diffwren found three change-relevant defects across the study. Ordinary review found those too, plus cases that helped guide the next revision. |
| [0.4 release trial · replaying earlier misses](0.4-release-trial.md) | Did tuning recover a missed combination without misclassifying a clean control? | In PyMC Extras, copying a nested scaling factor preserved one update and lost another. A separate extension test exposed a second contract affected by the same patch. |
| [0.6 verification benchmark · four real projects](0.6-verification-benchmark.md) | Can a reviewer tell a broken consumer from a missing observation? | An updated roster station passed its own tests but emitted files the previous station could no longer read. All three review approaches caught the defect in this controlled exercise. |

### Run a comparison yourself

The [blind exercises](../evals/README.md) generate disposable base and candidate snapshots. Give one fresh reviewer the task and a single export. Keep the expected outcomes with a separate evaluator until the report arrives. The [maintainer rubric](../evals/rubric.md) explains what counts as a reproduced defect, a clean result and an inconclusive result.

### Read the results in context

A repeated review of a PR is a new run on the same change. A seeded defect has a known answer. The agenda example appeared in the 0.7 reviewer guide, and the roster exercise was designed around the 0.6 guidance. Those controls measure application of a known technique. A previously unseen change gives a stronger check of independent discovery.

An open-source PR rarely has an exhaustive list of every defect. Read each real-project result with its pinned revisions, ordinary-review comparison where available, test paths, and platform or integration gaps.
