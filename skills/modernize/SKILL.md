---
name: modernize
description: >-
  Assess an aging change when asked to modernize or rebase a PR, or when
  a parent workflow detects base drift. Rebase viable work with jj,
  recommend rework or closure for obsolete designs, and honor local-only
  or assessment-only scope.
---

# Modernize

Check whether the goal and implementation still fit before rebasing.

## Guardrails

- Use `$tstack-jj` to inspect `jj status` and the task's changes. If the
  workspace contains unrelated edits or is in use, use `jj workspace add
  -r <tip> <path>`. Work on the task revisions, excluding the empty child.
- An assessment stops at a recommendation. In local-only mode return the
  verified tip and disposition to the caller before pushing, editing GitHub,
  linking or changing watches. For a requested PR modernization, update only
  the original PR bookmark against its saved pre-rebase SHA. Never merge,
  close or retarget. Use `$leaving-pr-comments` only for requested comments.

## Check intent and drift

In T3 Code use `pull_request_read` with body, diff, comments, threads and
checks, plus `pull_request_list` for related PRs. Outside T3 Code use
`gh pr view <url>` and `gh pr list -R <owner/repo>`. For local work without
a PR, use the caller's intended base, change IDs and goal.

Fetch the actual base and source remotes with `jj git fetch --remote <remote>`.
Record the fork and pre-rebase head commit IDs. Check the fetched PR head
against GitHub. Read the goal, reviews and full diff. Inspect
`jj log -r '<fork>..<base>'` and merged or open PRs for conceptual conflicts.

- Was the problem already solved or replaced?
- Did APIs, types, schemas, or ownership boundaries change?
- Was the touched code deleted, moved, or intentionally simplified?
- Would landing this restore old behavior or create two ways to do the same
  thing?

## Choose a disposition before pushing

- **MODERNIZE** when the goal and shape still fit. If behind, use the scoped
  `jj rebase` procedure in `$tstack-jj`. Resolve conflicts to preserve intent
  and newer invariants. Reassess any architecture clash. Compare the saved
  and new ranges with `jj interdiff`, inspect the final `jj diff` and run
  focused checks. Skip the rewrite if already current.
- **REWORK** when the goal still holds but a rebase keeps the wrong design.
  Explain the smallest rewrite and stop before pushing unless rework was asked.
- **CLOSE** when superseded, obsolete or no longer worth the cost. Cite
  evidence and stop. Do not rebase or close without permission.

## Publish and report

Only publish a verified MODERNIZE result when a PR update is in scope.
Use `$tstack-jj` to check that the PR bookmark followed the rebased commits.
If needed use `jj bookmark move <head> --to <tip>`. Recheck the saved
remote SHA and push only that bookmark. Skip a no-op push.
Immediately `link_pull_request` by full URL in T3 Code (or `link_pull_requests`
for the stack) and report failures. Reread the head. Use only **PR template
and proof** in `$file-pr` to follow the repository's GitHub PR template and
publish image or video proof to GitHub PR Artifacts for the verified head.
If monitoring was requested, hand off to `$babysit-pr` exactly once. Otherwise
stop only watches this workflow owns before handing back.

Lead with `MODERNIZE`, `REWORK`, or `CLOSE` and the reason. Include clickable
PR link, meaningful base-branch changes or conceptual conflicts, rebase/push
and check results, the artifact link when published and any unverified gaps.
