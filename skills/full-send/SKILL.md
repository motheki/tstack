---
name: full-send
description: >-
  When the user explicitly requests "full send" or invokes $full-send,
  finish, verify, review, file and watch the PR, then use Rebase and
  merge on the verified head once all gates pass.
---

# Full Send

Complete the task end-to-end unattended, from current state to a merged PR.
Only an explicit "full send" request or `$full-send` invocation starts
this workflow. A green check or review event cannot start it.

## Permissions granted

- Once the gate passes, land the PR with GitHub's Rebase and merge.
- Rebase the task commits onto the fetched base. Use `$tstack-jj` to
  create or move only the PR bookmark to the tested tip and check the
  pre-rebase remote SHA before pushing. Never push to the default branch.
- Run whatever direct proof or tests the change needs without asking first
  (including browser, simulator/device, app, or dev-server checks). This
  overrides ask-first test rules, not repo rules on *how* to test or what
  permanent CI tests to keep.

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
   `until: "merged"` when waiting. Unwatch before handoff or questions.
6. **Land the verified head.** When the gate passes use `pull_request_merge`
   in T3 Code if it supports selecting rebase with `expectedHeadSha` set to
   the verified `headSha`. Otherwise use
   `gh pr merge <url> --rebase --match-head-commit <sha>`. If repository
   rules or a queue prevent rebase, report the blocker. Never silently
   switch to squash or a merge commit, or use `--admin`. If the head
   changes, repeat proof, review and artifact verification before retrying.
   Reread the PR on an open or unknown result. While queued, keep the
   `merged` watch active. Verify the final state and resulting commit on
   the base through GitHub.
7. **Report.** Unwatch and share the PR link, landed commit, verified
   artifact URL and decisions made.

## Merge gate

Check the landing method and any existing auto-merge or queue settings
before pushing or waiting. Use `gh repo view <owner/repo> --json rebaseMergeAllowed`
and the base branch rules. If an existing automation could land unverified
changes or use a different method, resolve that conflict within the task's
permissions or report the blocker.

- Repository and queue rules allow Rebase and merge.
- The PR is open and ready for review. Proof covers every change in the
  diff and the verified PR artifact matches this head.
- All required checks and approvals passed. Configured review bots finished
  and each finding was fixed or dismissed with a reason.
- No human review still requests changes. If T3 omits the review decision or
  reviewed commit IDs, check those fields through the host API. Confirm
  required approvals apply to this head under the repository's rules.
- Branch is up to date with the target base and mergeable (`BEHIND` or
  `DIRTY` means rebase and re-verify).

## Asking the user

If blocked (cannot prove the change, merge gate cannot pass, ambiguous goal,
obsolete PR, or out-of-scope action like prod/data deletion), stop watching the
PR and use the harness question tool with the PR link, blocker, and options
(recommendation first). Decide everything else yourself and list those calls in
the final report.
