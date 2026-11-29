# Choosing a probe that can disprove a claim

Start with one user-visible expectation. Trace the changed value from its producer to a caller that consumes it, and identify what that caller assumes. Choose a concrete input that distinguishes correct behavior from a plausible failure.

For security concerns, use source evidence and defensive checks.

## Choose the comparison

Use the project's own revision system. For Git, these read-only views answer different questions. Run from the implementation checkout and resolve the named refs before relying on them.

| Assignment | Evidence that defines the target |
| --- | --- |
| “Check what I staged” | Inspect the index with `git diff --cached`, which compares it to HEAD when a commit exists. Execute an isolated copy of the indexed files so later edits cannot mask a failure. |
| “Check my uncommitted changes” | Compare the working files to HEAD, and inspect untracked inputs from `git --no-optional-locks status --short --untracked-files=all`. A diff of tracked files alone can omit a required helper. |
| “Review this branch” | Identify the intended destination from the request, PR or repository evidence. Compare from the merge base, e.g. `git diff <target>...HEAD`. Status only describes local changes. A branch's tracking remote can point to the contributor's own feature branch. |
| “Review everything I have locally” | Include the branch changes and relevant staged, unstaged and untracked inputs. State whether the verdict covers the working version or a narrower submission snapshot. |
| “Is this PR ready?” | Read the PR's base repository, base branch and head SHA from the host. Make a disposable clone of the checkout, fetch the head there (on GitHub, `git -C <scratch> fetch <base repository URL> pull/<number>/head`) and check out `FETCH_HEAD`. Fetching into the user's checkout writes refs and objects to it. Compare from the merge base of that head and the live target tip. If the local branch differs from the pushed head, say which one the verdict covers. |

Give a snapshot without revision history a usable identity such as its supplied label and the relevant file fingerprints. If the target moved, keep completed observations pinned and recheck the paths the intervening changes affect.

## Pick the next probe

| Signal in the change | Follow it to | Useful comparison |
| --- | --- | --- |
| A collection grows or gains an end item | Index lookup, pagination, export and display | Last valid item, first out-of-range value, and the value returned through the public caller |
| A new default or field appears | Loader, migration and save path | A record produced by the base versus one created by the candidate |
| Separately deployed tools exchange an artifact | The producing command and the actual receiving version | Pass a real artifact from producer to consumer in the supported rollout order. Compare the decoded values. A same-version round trip can hide matching mistakes. |
| A cache is populated earlier | Update, invalidation and repeated reads | Read before and after a real edit within the same session |
| A retry or cancellation path changes | The observable operation and the owner of its resources | Cancel before completion, then perform the next supported operation and inspect the final state |
| One operation affects several pieces of state | The caller that can observe a partially completed operation | Establish the promised failure semantics. Exercise an ordinary rejection or interruption and inspect the state that a subsequent caller actually sees. Some APIs explicitly permit partial success. |
| Work that once crossed a boundary incrementally now crosses it as a group | The first consumer that must accept the whole group | Check what limits that consumer imposes. Compare the old and new paths with a realistic workload near a relevant limit. Small happy-path tests can pass even when a supported workload no longer fits. |
| Two supported forms take different paths | A caller that combines them | Verify a mixed input with an independent oracle, then inspect the downstream state after updating or reloading |
| A bug fix lands in the caller where the symptom was reported | Every supported entry point that reaches the same faulty value or state | Send the original trigger through a second documented path. A guard at the reporting site can leave the shared defect reachable elsewhere. |
| The patch adds its own parsing, validation, escaping or conversion | The project helper or invariant that existing callers use for the same job | Give both paths an input the shared helper treats specially. Compare what the downstream consumer receives. |
| A new rejection or error path appears | The caller that receives the error and any state written before it | Send malformed, empty and boundary input through the public entry point. Check the exit status or error type, the message the user sees, and whether earlier valid data survives. |
| A fix changes a search, comparison or loop that can exit early | Inputs where neighboring entries compare equal, repeat or sit at an extreme | Use the reported trigger on a supported custom configuration with duplicate or tied entries, and on the largest and smallest representable values. Compare against an exhaustive scan or another independent oracle. |
| A changed format, key or name is also written by tests the default run skips | End-to-end, browser, integration and fixture code that builds or reads the artifact independently | Search those files for the old format. They encode the previous contract and show which consumers the green unit suite never exercised. |
| Behavior depends on the platform or environment | File paths, line endings, encodings, locale, time zone, optional dependencies and supported configurations | Run the decisive probe in a supported setting that differs from the developer's. If that setting is unavailable, name it as a limit instead of extrapolating from one environment. |

### When a passing test is ambiguous

Use the same test input, assertion and runner on both revisions if the test also fits the base. Record the failure point. An import error, absent fixture or skipped browser cannot demonstrate the original defect. When the base lacks the whole interface, get expected behavior from an existing consumer or documented example. If a fixture replaces the component that matters, separate the behavior demonstrated in the fixture from behavior observed in the application.

For example, a timeout test may observe a worker's cancellation signal even when the job still holds a slot. If the scheduler promises to release the slot, enqueue a second job at capacity and observe whether it starts. That checks the consequence at the consumer.

When repeated runs disagree, record the input, initial state, scheduling condition and observed frequency. Prefer a controllable event or a deterministic fixture over an arbitrary sleep. If attribution is still uncertain, report the observation and what would distinguish a product failure from an environment failure.

### Preserve the candidate

- For committed revisions, disposable archives or independent checkouts often suffice. Verify whether generated assets, submodules or fixtures are required before trusting the result.
- For uncommitted changes, capture the working state that the requester wants reviewed. An archive of a commit omits local edits. If the exact input cannot be reconstructed, qualify the result for that target.
- A read-only source mount can still point at writable databases, caches and dependency directories. Use disposable data or redirects supported by the project. Hash relevant pre-existing local edits when a status listing alone cannot show whether their contents changed.
- Discovery can write before the first test. Resolve the tool's project root, cache location and any editable-install or symlink target first. If the indexer only supports the original checkout, use direct source reads and search there. In paired reviews use separate scratch roots, including private writable caches.

### Interpret the baseline

On GitHub, read the base repository and branch name from the PR, then resolve that branch in a separate read. For example, for a PR targeting the base repository's `main`, `gh api repos/OWNER/REPO/git/ref/heads/main --jq .object.sha` returns the branch tip. Compare it with the pinned merge base and candidate. Use the host's corresponding branch record for another provider or a frozen export. Report the source of each revision when they disagree.

If only the candidate fails, determine whether the expectation still applies. A request to remove a deprecated option can legitimately break an old test that requires the option to succeed. A supported option that breaks in the same parser is a separate finding. If both revisions fail, establish whether the change makes the older defect reachable through a new workflow. If the base lacks the feature, use the agreed contract or an independent oracle and disclose the comparison limit.
