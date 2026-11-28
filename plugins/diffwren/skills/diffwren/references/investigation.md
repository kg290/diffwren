# Choosing a probe that can disprove a claim

Start with one user-visible expectation. Trace the changed value from its producer to a caller that consumes it, and identify what that caller assumes. Choose a concrete input that distinguishes correct behavior from a plausible failure.

| Signal in the change | Follow it to | Useful comparison |
| --- | --- | --- |
| A collection grows or gains an end item | Index lookup, pagination, export and display | Last valid item, first out-of-range value, and the value returned through the public caller |
| A new default or field appears | Loader, migration and save path | A record produced by the base versus one created by the candidate |
| A cache is populated earlier | Update, invalidation and repeated reads | Read before and after a real edit within the same session |
| A retry or cancellation path changes | The observable operation and the owner of its resources | Cancel before completion, then perform the next supported operation and inspect the final state |

### Worked reasoning from the Music Blocks trial

The task widened a musical frequency table. A successful lookup of A7 demonstrated the requested range change. That check said little about the caller that interprets a number as either an index or a frequency. The default candidate table held 97 entries, making 96 its last valid index. Trying 97 through the caller exposed an inconsistency between the displayed note and the frequency used for playback. The same input had worked as a frequency on the base.

### Preserve the candidate

- For committed revisions, disposable archives or independent checkouts often suffice. Verify whether generated assets, submodules or fixtures are required before trusting the result.
- For uncommitted changes, capture the working state that the requester wants reviewed. An archive of a commit omits local edits. If the exact input cannot be reconstructed, qualify the result for that target.
- A read-only source mount can still point at writable databases, caches and dependency directories. Use disposable data or redirects supported by the project. Hash relevant pre-existing local edits when a status listing alone cannot show whether their contents changed.

### Interpret the baseline

A failing candidate and passing base under equivalent conditions establish a regression. If both fail in the same way, inspect the requirement and its scope. A changed feature can also make an older defect reachable through an ordinary workflow for the first time. Record both the newly reachable input and where the underlying behavior originated. If the base lacks the feature entirely, use a contract or an independent oracle for the new behavior and disclose that a direct comparison is unavailable.
