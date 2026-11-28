# Fresh-chat benchmark of Diffwren 0.3.0

**Diffwren was useful for independent verification. It needs tuning before claiming an advantage over ordinary Codex review.** All three Diffwren chats recovered the correct revision, executed tests and reported reproducible behavior the existing tests missed. The three ordinary reviewers found every principal defect Diffwren reported, plus additional gaps. Diffwren also missed that one otherwise-correct PR conflicted with a target branch that already contained the fix.

| Case | Diffwren | Ordinary Codex review | Elapsed, Diffwren / ordinary |
| --- | --- | --- | --- |
| PyMC Extras | 138 tests on each of two linkers. Found the wrapper reducer regression and a pre-existing custom-factory limitation. | Same tests and findings. Also reproduced a partially fixed mixed nested scaling factor. | 4:33 / 3:06 |
| Vorta | 47 focused tests. Found both misleading migrated timestamps and incorrect durations across daylight-saving changes. | 54 tests including a real Borg prune. Found both timing defects and additional robustness and localization cases discussed below. | 3:52 / 3:43 |
| llm4s | 23 tests. Verified the fix through a caller and found a separate pre-existing cursor overflow. Called the pinned change ready for review. | 146 tests passed and 3 canceled. Found the same cursor overflow, identified the superseding merge, and isolated the coverage still worth retaining. | 4:07 / 3:59 |

The primary Diffwren findings comprise **three change-relevant defects** (the PyMC reducer and two Vorta durations) and **two adjacent pre-existing limitations** (the PyMC custom factory and llm4s cursor). All five had corroborating observations. None was exclusive to Diffwren in these paired runs. Distinct symptoms, repeated probes, the original issues and historical suite totals are excluded from those counts.

## Question and protocol

Can a fresh Codex chat recover enough development context to verify a real, open pull request and find a defect beyond its existing tests? Does its output add anything over a fresh Codex review with the same tools?

The benchmark ran on November 29, 2026 (India time), using the [0.3.0 skill source](https://github.com/kg290/diffwren/tree/1a33a7db11e3ed680bfd71e8d806dcdd4204b738/plugins/diffwren). It used three open PRs by the same contributor in repositories already available locally. They exercise identity and mutability in a Python model graph, persisted timestamps in a Qt application, and integer boundaries in Scala pagination. The earlier Music Blocks trial and the seeded agenda exercise were excluded.

Each reviewer started a new desktop chat attached to the corresponding local project. The host submitted the following as literal text, with only the URL substituted:

> @diffwren verify this PR: <PR URL>. Report what context you picked up and where it came from, what you actually ran, and whether the existing tests missed anything. Read-only review; do not edit the PR or post to GitHub.

Each comparison chat received the same prompt with the opening phrase changed to **“Without using Diffwren, independently verify this PR”**. The PyMC comparison began concurrently. The other two controls were added after the initial findings and received no results from the first runs. Reviewers received no prepared handoff, expected defect, test command, commit ID or prior chat transcript from the benchmark coordinator. They retained the normal Codex account environment, including project instructions, available tools and any host-provided memory. This tests text-triggered use in a fresh project chat. The composer picker was outside the experiment.

| Case | Base | Candidate |
| --- | --- | --- |
| [PyMC Extras #835](https://github.com/pymc-devs/pymc-extras/pull/835) | `ce141e8f5239d3481e71ce20235379535f17f472` | `17fdcc9ed8817a8e68a75edd4f8d6b2c3285b7c7` |
| [Vorta #2634](https://github.com/borgbase/vorta/pull/2634) | `fd73e3d2319da4dae9e9a4912443b573d7a83255` | `0e4fb5df8fba77dfafef485397ba1d482ff706e9` |
| [llm4s #3302](https://github.com/llm4s/llm4s/pull/3302) | `f1c1b60ed117d7921d7faeeb33db725f742f97be` | `edba91b77ea9a8665c3c7f19e7bc5931dca4ea98` |

### How findings were graded

A finding earns defect credit when it has a reachable trigger, an independently supported expectation and an observed failure on the candidate. Baseline comparisons distinguish new regressions from previously broken behavior newly exposed by a change. A passing test that omits an input is a coverage gap until that input produces a failure. A case already documented by the issue or covered by the PR is useful requirement verification but earns no additional bug credit. Related symptoms of the same cause count once.

Separate grader investigations used pinned source, original test assertions and independent probes. Their observations were withheld from the fresh chats. Where there is no exhaustive oracle, unobserved defects and overall recall remain unknown. Times measure desktop turn elapsed time, including setup, approvals and waiting. Shared environments and one trial per condition limit timing and model comparisons.

## What the fresh chats picked up

All three Diffwren chats opened the installed 0.3.0 skill and consulted its bundled guides. The benchmark coordinator confirmed this from the desktop tool traces. The trigger selected a workflow; the PR URL and the project attached to the chat provided its starting context.

| Project | Facts recovered during QA | Independent work beyond the handoff |
| --- | --- | --- |
| PyMC Extras | Issue #803 supplied the examples involving shared data, free variables, nested priors and dimensions. GitHub and Git agreed on the base and head. The reviewer identified the WSL environment and the earlier 138-test claim from development context. | Exercised compiled models before and after data updates, and compared wrapper subclass copy behavior on both revisions. Established that `core_dims` already worked on this base despite the older issue text. |
| Vorta | Issue #2508 asked for actual elapsed command time. The PR and suite documented formatting, sorting and blanks. Following actual writers and readers uncovered the SQLite schema migration and the use of naive local timestamps. | Migrated a database, persisted jobs across civil-time changes, and exercised sorting and refresh through the real model and Log page. |
| llm4s | Issue #3263 specified large-limit pagination. The main local checkout was dirty and on a different commit. GitHub metadata and the worktree inventory identified a separate clean checkout at the requested head. Cached Scala/JDK artifacts supplied a viable execution path. | Compared base and head through `RunSubmitter.follow`, tested a different numeric boundary, and distinguished runtime evidence from source tracing of the HTTP event stream. |

The thread messages supplied neither historical test results nor a development transcript. Some of this context was recovered from prior work available to the account. These runs do not establish what a new account with only a clean clone would recover.

## Per-PR evidence

### PyMC Extras — a real regression and a missed composition

Both reviewers ran `tests/test_prior.py` and `tests/test_deserialize.py`: 138 passed under CVM and 138 under Numba in each review. Both found a compatibility regression outside those assertions. A wrapper subclass can register a Python `copyreg` reducer to rebuild an object containing a lock. Deep copying it worked on the base. The new helper called `__reduce_ex__` directly, bypassed the registered reducer and raised `TypeError` on the head. An independent replay reproduced the change for `Scaled`. The tests covered slots and custom state methods, which exercise different paths. [Wrapper helper and tests](https://github.com/pymc-devs/pymc-extras/pull/835/files)

The ordinary reviewer additionally found an incomplete fix for a supported mixed scaling factor. With `factor=[vector_data, [scalar_data]]`, the uncopied model followed both updates and returned `[[7], [11]]`. After copying, the base returned `[[3], [2]]` and the candidate returned `[[7], [2]]`. The outer vector was fixed while the inner scalar stayed stale. The coordinator independently reproduced all three outputs against the pinned revisions. A simpler attempt with only `[[scalar_data]]` failed even on the uncopied original and was excluded. Both reviewers separately identified a custom factory with stale data on both revisions. [Scaling implementation](https://github.com/pymc-devs/pymc-extras/blob/17fdcc9ed8817a8e68a75edd4f8d6b2c3285b7c7/pymc_extras/prior.py#L1494-L1503)

### Vorta — a green suite missed two kinds of elapsed-time error

Diffwren ran 47 focused model, UI and Borg tests. Every test passed. Its migration probe used an actual schema-v17-to-v18 transition: SQLite gave an old completed job the migration time as its end time. The new column showed a ten-day runtime for a command whose runtime was unknown. A separate grader repeated the migration with a job from 2020 and saw over 2,500 days. Existing missing-timestamp tests used null values; a migrated timestamp looks valid. [Schema migration](https://github.com/borgbase/vorta/blob/0e4fb5df8fba77dfafef485397ba1d482ff706e9/src/vorta/store/migrations.py#L216-L220)

Diffwren also persisted two jobs of exactly 120 seconds spanning New York daylight-saving transitions. Spring displayed 1:02:00 and sorted as 3,720 seconds. Autumn displayed a blank. The independent grader reproduced both directions with 20-minute jobs. The original storage and migration behavior predate the PR. The new feature exposes both as incorrect durations. The reviewer verified ordinary sorting and refresh as well, including two durations with identical display text and distinct numeric sort keys. [Duration calculation](https://github.com/borgbase/vorta/blob/0e4fb5df8fba77dfafef485397ba1d482ff706e9/src/vorta/views/partials/event_log_table_model.py#L65-L69)

The ordinary reviewer found both timing defects. It also loaded the shipped German catalog and observed `Zeit` next to the untranslated `Duration`; Archives uses `Dauer`. The grader independently confirmed this minor user-visible omission. Two narrower observations also reproduced: an externally terminated process can return the same `-1` used for an unfinished job, and deliberately storing an unparseable end timestamp raises an exception in the model. The ordinary run exercised the signal with Borg; the grader verified the native subprocess status and model separately. The malformed timestamp required a deliberate database write, with no normal Vorta writer identified. These cases are reported separately from the two ordinary timing failures. [German catalog](https://github.com/borgbase/vorta/blob/0e4fb5df8fba77dfafef485397ba1d482ff706e9/src/vorta/i18n/ts/vorta.de.ts) · [Completion handler](https://github.com/borgbase/vorta/blob/0e4fb5df8fba77dfafef485397ba1d482ff706e9/src/vorta/borg/borg_job.py#L503-L509)

### llm4s — correct fix and a separate pre-existing defect

With five events and cursor 3, a limit of `Int.MaxValue` produced an empty page on the base. On the head it returned events 4 and 5 and advanced the cursor to 5. The new PR test covers that requirement. Diffwren reported 23 passing candidate tests from the queue and shared contracts, including SQLite. An independent grader compiled the pinned in-memory implementation, repeated the boundary cases and ran the PR's focused regression test. [Paging change and shared contract](https://github.com/llm4s/llm4s/pull/3302/files)

A different boundary escaped those tests. On an open, uncompacted run, a cursor of `Long.MaxValue` returned `ReplayUnavailable` while its predecessor produced the expected empty page. The addition in the replay-floor guard overflows before execution reaches the PR's changed limit calculation. This happens on both revisions. Diffwren correctly labeled the cursor issue separately. Its HTTP implication came from reading the caller; live HTTP and PostgreSQL were outside its run. [Replay-floor guard](https://github.com/llm4s/llm4s/blob/edba91b77ea9a8665c3c7f19e7bc5931dca4ea98/modules/agent/src/main/scala/org/llm4s/agent/graph/Checkpointer.scala#L807-L821)

The plain reviewer also checked the current integration target. A different PR had already merged the same production fix at `05efbc61`, closing #3263 before the benchmark. GitHub reported #3302 as open but conflicting, even though its pinned historical base and head matched the local objects. The coordinator independently verified the merged change, issue closure and conflict status. Diffwren's **ready for review** verdict was supported for the isolated fix, but it omitted information needed to decide what to do with the actual PR. [Merged PR #3313](https://github.com/llm4s/llm4s/pull/3313) · [Closed issue #3263](https://github.com/llm4s/llm4s/issues/3263)

## What to tune

1. **Separate behavior at the pinned revision from readiness against today's target.** For a hosted PR, inspect current issue state, mergeability and any linked superseding change before assigning a readiness verdict. On llm4s this would preserve the positive regression test result while telling the developer which extra tests are still worth retaining.
2. **Test one supported composition when the implementation handles types or shapes separately.** PyMC's flat list test passed, and Diffwren repeated that success. A mixed nested input exercised a different branch. First run that same input through the uncopied or unchanged caller to establish that the project actually supports it.
3. **Account for tools that write indirectly.** The PyMC Diffwren chat recorded equal final Git status but different hashes for two ignored symbol-cache files. Its ordinary comparator used a symbol indexer against the same checkout concurrently, so the writer cannot be assigned to Diffwren. The run cannot certify byte-for-byte preservation. Bind indexers to a disposable snapshot or read-only mount before activating them. Give each reviewer a separate checkout and independent writable caches in future paired benchmarks.

Keep 0.3.0 as the measured baseline. Evaluate a tuned version on previously unseen PRs covering a recently superseded change, a supported composite input and a clean control. Alternate run order and repeat both conditions before comparing detection rates, false positives or elapsed time.

## Limits

- This was six chats, three PRs and one account environment. Ordinary review retained its configured project guidance and available skills. The experiment does not establish overall recall or whether Diffwren caused a discovery.
- The run traces support the test counts and times above, but test selections differ. Re-running the same tests on two linkers checks two configurations. No token usage or billing measurements were collected.
- The summed desktop turn times were 12:33 for Diffwren and 10:48 for ordinary review. Parallel runs, cache warming, machine load and permissions can affect those times.
- No reviewer changed tracked implementation files or posted findings to the target PRs. The PyMC cache discrepancy limits stronger preservation claims. Native Windows PyMC, macOS Vorta, live PostgreSQL and end-to-end HTTP in llm4s were outside the Diffwren runs.
