---
name: full-send
description: Trigger this if the user says 'full send'.
---

# Full Send

Complete the task end-to-end unattended, from current state to a merged PR.
Only assume this autonomy when the user explicitly says "full send".

## Permissions granted

- Merge the PR once the merge gate passes.
- Force-push this task's branch with `--force-with-lease` after a rebase.
- Run whatever direct proof or tests the change needs without asking first
  (including browser, simulator/device, app, or dev-server checks). This
  overrides ask-first test rules, not repo rules on *how* to test or what
  permanent CI tests to keep.

## Steps

1. **Finish the change:** Create a branch if on the default branch. Make the
   smallest change that solves the goal.
2. **Prove it:** Verify every change directly (repro before/after, repo checks,
   or running the app for UI/runtime work). Delete temporary repro tests unless
   they clear the repo's testing bar.
3. **Review** the change on the freshly fetched target base with `holland`
   (latest Codex Sol). Rebase first if needed and rerun proof. Resolve
   substantive findings before filing. Report a blocked review honestly.
4. **File** or update a non-draft PR with `file-pr`. Include verification,
   the review result and model attribution. Link every layer in T3 Code.
5. **Babysit** with `babysit-pr`. Prove fixes and recheck changed behavior
   with `holland` before pushing. In T3 Code the owning thread uses
   `watch_pull_request` with `until: "merged"` when waiting. Resume at
   this step on a wake. Use `unwatch_pull_request` before handoff or questions.
6. **Merge:** When the merge gate passes, merge via the repo's normal method
   (never `--admin`). In T3 Code use `pull_request_merge` with
   `expectedHeadSha` set to the verified `headSha` from `pull_request_read`.
   If the head changed, repeat proof and review on the new diff.
   Reread the PR if the result is open or unknown. While a queue or automatic
   merge is pending, keep a `merged` watch active. Verify the final state
   and retrieve the merge commit from the host if T3 omits it.
7. **Report:** Share the PR link, merge commit, proof, and decisions made.

## Merge gate

All true on the latest commit:

- Proof covers every change in the diff.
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
