# Working on Diffwren

Make each logical change on a topic branch and open a pull request against `main`. Include the behavior or documentation change, its verification and any remaining coverage limits. Merge after reviewing the diff and checking the result. Keep every project-content change in the PR history.

Keep the primary skill and its references inside `plugins/diffwren/skills/diffwren/`. Each companion lives in a sibling directory named for its invocation. A standalone install receives only the selected skill's directory, including its references and license. Update the plugin version when changing the installed package. Keep machine-specific handoffs and scratch files out of commits.

The plugin itself runs read-only QA. Work on this repository can improve the verifier and its examples. During a QA run on another project, preserve its source, tests, fixtures and local changes.
