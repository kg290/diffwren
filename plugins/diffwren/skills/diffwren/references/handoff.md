# Preparing a reviewer handoff

Use a handoff when another agent or session will verify the change. The development agent extracts the packet from the available work. Give the reviewer enough information to reach the same candidate, reproduce the setup and find an independent source for the expected behavior.

## A packet a reviewer can act on

| Field | Useful content |
| --- | --- |
| Task | The request in the user's words and a link to its source. Include an acceptance example when the requester supplied one. |
| Upstream expectations | Point to any applicable contribution rule or maintainer decision already identified, including its scope. Label any observed convention as such. |
| Target | Repository, base, candidate, and whether the target includes local changes. For a PR, include the reviewed head, merge base and observed target-branch tip. Include issue or merge status with its source and time when it affects submission. |
| Operations | Working directory, relevant runtime, test entry point, required local fixtures and how to obtain an isolated copy. Supply a command's working directory if it changes the meaning. |
| Evidence | Say who observed the result, on which revision and where the reviewer can inspect it. A developer's summary of a passing suite remains a reported result until independently verified. |
| Assumptions | Include an interpretation only if it changes what the reviewer needs to verify. Identify who inferred it and what remains to be tested. Leave out speculative diagnoses that would steer a fresh investigation. |
| Unknowns | State missing inputs or ambiguities that could change the verdict. If a reviewer needs a private fixture in a different environment, identify its purpose and access requirement without putting its contents in the packet. |

### Example packet

> **Task** — Resume an interrupted download. The request says a resumed file must match an uninterrupted one.
>
> **Target and entry points** — The supplied base and candidate snapshots include the downloader and the command that writes its output. The development session used a local HTTP fixture with range support. Its location and launch command are in the attached test log.
>
> **Reported verification** — The implementer reports that the candidate’s downloader tests passed. The attached log records fixture setup only.
>
> **Unknown** — There is no captured response for a server that ignores range requests.

Keep the example’s structure only where it helps. For a dirty checkout, name the staged, unstaged and untracked inputs that matter and confirm the receiving environment can access them. Comparing a clean archive of HEAD with a patch that exists only on the developer's machine would verify the wrong software.

When an issue description and a later decision disagree, point to the decision and its author. An implementer's interpretation alone cannot settle the conflict. If the difference would change the verdict and the intended contract remains unclear, report the ambiguity.

If the head changes during the run, attribute completed checks to the old head. Inspect the intervening diff before deciding which probes to repeat. A report copied into a fresh session should carry its revision with it.

For a direct transfer, give the receiving agent the packet and ask for the final QA report. Supply pointers to source or logs for optional inspection. If the host exposes neither prior work nor a packet, recover the task and setup from the checkout and record any material gap. The receiving reviewer owns the independent investigation.
