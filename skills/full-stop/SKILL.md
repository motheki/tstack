---
name: full-stop
description: >-
  When asked for "full stop", including a closing "Full stop.", finish,
  prove, review, file and monitor the PR until ready for human handoff.
  Always leave it open and unmerged.
---

# Full Stop

Complete the task end-to-end until the PR is ready for the user to merge. Never
merge it.

## Permissions and guardrails

- Rebase this task's jj commits onto the fetched base to keep history
  linear. Use `$tstack-jj` to create or move just the PR bookmark to the
  tested tip, verify the previous remote SHA and push only that bookmark.
- You may run direct proof and tests without asking first (browser, device,
  app, dev server), overriding ask-first test rules.
- Check live PR state with `pull_request_read` in T3 Code.
- **Never merge**, enable auto-merge, enter a merge queue, push to the default
  branch, or delegate merging. Disable existing auto-merge and remove the PR
  from any merge queue before starting and before each push. If T3 lacks
  queue or auto-merge controls, use the host's controls for those operations.
  Verify both are off before pushing or handing back. If unable, stop and
  report the blocker.

## Steps

1. **Finish the change.** Use `$tstack-jj` for all local work. Inspect
   `jj status` and the intended base. For an existing PR save the original
   remote head SHA before editing. For new work use `jj new <base>@<remote>`
   if a fresh change is needed. Keep unrelated work separate, make the
   smallest fix and describe the task tip before verification.
2. **Prove it.** Fetch the target base. If it moved, use `$modernize` in
   local-only mode to assess and rebase before review. Verify every change
   directly with a reproduction, repo checks or the running app. Remove
   temporary tests unless they clear the repo's bar. Capture an image or
   video of the result on the final tip.
3. **Review.** Once checks pass, run `$holland` on that diff. Fix substantive
   findings and repeat proof and review for changed behavior. Stop and
   report if review is blocked.
4. **File.** On approval pass the original remote SHA, tested tip SHA,
   review and proof to `$file-pr`. Open or update the PR following the
   repository's GitHub PR template. Publish verified image or video proof
   to GitHub PR Artifacts and include the link and review result in the
   body. Mark ready when verified. Link every layer in T3 Code.
5. **Monitor.** Once the PR and proof are verified, the owning parent
   runs `$babysit-pr` once. On a CI or review wake resume that watch.
   When a reply is needed use `$leaving-pr-comments`. On a fix, rebase or
   new head, reconcile intervening work, then repeat steps 2–4 against
   the newly verified remote SHA. Retain the active watch and avoid a
   duplicate push. In T3 Code use `watch_pull_request` with
   `until: "checks"` when waiting. Unwatch before handoff or questions.
6. **Stop at the gate.** Confirm on live GitHub that the PR is open, up to date
   with the base branch, mergeable, not draft/`WIP:`, auto-merge is off,
   required checks are green, review bots and human requests are resolved,
   and the artifact matches the live head. Stop watching and hand off
   for the user's Rebase and merge. Never perform that action yourself.

## WIP on pushback

If the PR is open and the user pushes back in any way (disagrees, asks for
changes, or questions the diff), mark it WIP before investigating or editing.

1. Use `pull_request_update` with `ready: false` and prefix the title with
   `WIP:`. Outside T3 Code use `gh pr ready <url> --undo` and `gh pr edit <url>`.
2. Confirm auto-merge is off and not in a merge queue. (If already merged or
   closed, stop and report immediately.)
3. Keep draft + `WIP:` while iterating or if handing back unresolved. Once
   resolved, pushed and verified with fresh PR proof, remove `WIP:` and
   mark ready (`ready: true` or `gh pr ready <url>` outside T3 Code) so CI
   and bots run before stopping at the gate.

## Handoff and blockers

Report the PR link, head SHA, readiness state (ready / waiting on human
approval / blocked), artifact URL, review outcome and risks. Confirm whether
the PR is open, unmerged and draft or WIP. If blocked (cannot prove,
ambiguous goal, obsolete PR, or out-of-scope action), stop watching and ask the
user with the question tool (recommendation first).
