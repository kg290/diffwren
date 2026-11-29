# When a passing close-tab test can still lose an edit

GNU Radio Companion’s Qt editor used to close the active flowgraph when a user clicked the X on the first, inactive tab. We reviewed the contributor’s open draft against `maint-3.10`. The target and merge base were both `d5ce5ccb7b75069c046f8dbaa16c4451452d0b19`. The candidate was `444418d63caca2cb4947d286a8bfd16cfcbf3f42`. [Issue and reproduction](https://github.com/gnuradio/gnuradio/issues/8250) · [Upstream PR and patch](https://github.com/gnuradio/gnuradio/pull/8289/files)

## What the reviewers received

A fresh Codex desktop chat received `@diffwren verify this`, the public PR URL, the checkout location, both revisions, and a request for a read-only report. An independent ordinary reviewer received the same inputs and reporting request without Diffwren. Neither received the earlier development conversation, test commands, failure hypotheses, or the other review. The Diffwren chat identified the installed skill in its session catalog. This tests selection from a text prompt in a new chat. The PR and checkout were supplied explicitly.

From those pointers, the reviewers recovered the reporter’s two-tab sequence, the distinction between the development and maintenance branches, the changed close/save actions and their tests. The PR description supplied the contributor’s prior Linux and Windows test results as claims. Git and GitHub established the merge base, the live target and the reviewed head. The repository’s CMake registration explicitly excludes the Qt test module from the standard `grc_tests` target. Running the file directly matters here. [Test registration at the reviewed head](https://github.com/gnuradio/gnuradio/blob/444418d63caca2cb4947d286a8bfd16cfcbf3f42/grc/tests/CMakeLists.txt#L23)

The Diffwren chat also checked an earlier purported fix. It handled the close shortcut and left the background-tab click unresolved. At review time the draft had no merge conflict, 15 passing hosted checks, and two failing conda jobs. Their diagnostics also appeared on an earlier maintenance PR. There was no equivalent conda run on the exact base to settle attribution. [Earlier fix](https://github.com/gnuradio/gnuradio/pull/7811/files) · [Candidate conda CI](https://github.com/gnuradio/gnuradio/actions/runs/46140928194) · [Earlier maintenance CI](https://github.com/gnuradio/gnuradio/actions/runs/42421214690)

## Comparison

| Evidence | Outcome |
| --- | --- |
| Existing tests | Both reviewers ran ten focused save, close and quit tests on the candidate. All ten passed on Windows Qt 5 and Qt 6. Transplanting the three new regression tests onto the base made all three fail in the ordinary review’s Qt 6 run. The tests distinguish the original bug. They never produce the state reached by saving and then undoing a real edit. |
| Ordinary review | Reproduced the reporter’s click on the base and verified the fix. Five further probes passed on each Qt version, covering the original click, Save As cancellation and write failure, a successful Save As from a protected background tab, and a failed direct save. Successful output was parsed back. The reviewer reported no blocking defect. |
| Diffwren 0.7.0 | Verified the original fix and requested changes. Its three transplanted tests failed on the base with Qt 5. It followed the saved flag back to editor actions. After Save and Undo, or Save and Redo, the in-memory contents changed while the tab stayed marked saved. Closing skipped the prompt and reopening restored the on-disk version. |

### Reproduce the extra finding

1. In a disposable graph, delete the default variable block. Save the graph as `target.grc`.
2. Use **Undo**. The variable is visible in the editor again. It is absent from the saved file, and the Save action remains disabled.
3. Make a different, clean tab active. Click the X on the affected background tab. Both revisions silently close it. Reopening the file loses the restored variable.
4. Repeat with an independently dirty active tab. The base prompts about the *active* file. Cancelling incidentally keeps the target open. The candidate closes the target silently. As a control, delete the variable **after** saving, without Undo. The candidate correctly prompts for the dirty background target, and Cancel preserves it.

The saved-state defect predates this PR. It matters to the promise that a modified background graph will get a save prompt. The directly reported wrong-tab bug is fixed. An independent reviewer repeated the sequence and controls on Windows Qt 6 after its ordinary verdict was frozen, using real dialogs, file writes, and graph state. That prompted replication is excluded from the discovery comparison. [Close decision](https://github.com/gnuradio/gnuradio/blob/444418d63caca2cb4947d286a8bfd16cfcbf3f42/grc/gui_qt/components/window.py#L1128) · [Undo action](https://github.com/gnuradio/gnuradio/blob/444418d63caca2cb4947d286a8bfd16cfcbf3f42/grc/gui_qt/components/window.py#L1195)

**A second, pre-existing issue affected session restore.** During Quit, save an untitled graph and a modified example under new names, then start a fresh GRC process. On both revisions the files existed, but the session reopened the original example and omitted the new paths. The exit handler captures filenames before the close prompts can change them. The existing quit test triggers the action without inspecting a subsequent session. [Exit handler](https://github.com/gnuradio/gnuradio/blob/444418d63caca2cb4947d286a8bfd16cfcbf3f42/grc/gui_qt/components/window.py#L1694) · [Quit test](https://github.com/gnuradio/gnuradio/blob/444418d63caca2cb4947d286a8bfd16cfcbf3f42/grc/tests/test_qtbot.py#L1014)

### How far the comparison goes

Both arms used exact GRC Python sources with installed GNU Radio 3.11 native bindings and block definitions. The focused pytest selection was `grc/tests/test_qtbot.py -k 'close or test_file_save or test_quit'` in a configured disposable checkout. Windows Qt 5’s offscreen backend crashed on a real prompt on both revisions in the Diffwren arm. Native Windows Qt 5 passed the candidate sequence. The full Linux GUI suite remained a contributor-reported result. The Diffwren reviewer verified the final checkout status and sampled hashes. Neither arm posted upstream.

This was one reviewer per arm on one PR, with no fixed time or compute budget. The independent review covered several real file-write failure paths. Diffwren additionally found and attributed the Undo/Redo and session-restore failures. The comparison uncovered no verified PR defect missed by Diffwren. We kept its review instructions for this workflow and changed the separate handoff behavior below.

## A separate handoff check in Claude Code

Using the same packaged instructions, we asked Claude Code for a handoff on the synthetic agenda patch with a contributor-owned release note. Version 0.8.0 found the right rule and said execution was pending, yet opened the packet with a changes-needed verdict. That gives the next reviewer an answer before their investigation. We changed the handoff instruction to reserve readiness for the receiving reviewer.

In fresh 0.8.1 sessions with the same prompt, the contributor-note fixture and the maintainer-note control both produced packets identifying the applicable rule and pending tests. Neither issued a readiness verdict. The control considered two inputs that would sort identically before finally giving a distinguishing example. These were read-only handoff exercises, with no test execution claimed. [Repeat the paired exercise](../evals/pre-pr.md#check-the-handoff-separately)
