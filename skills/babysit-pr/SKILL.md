---
name: babysit-pr
description: >-
  Monitor a PR when asked to watch or babysit it, or when a shipping
  workflow hands off a published PR. Resume on CI, review, head or base
  changes, verify proof and report readiness. Monitoring alone never
  authorizes merging.
---

# Babysit PR

Use one watcher per PR. Only the owning parent thread watches. A delegated
child reports the PR URL, head SHA, checks and reviews to its parent and stops.
Keep the caller's permissions, review requirements and stop condition.
A wake resumes the existing task. Never start a shipping workflow on a wake.

## Handle current state and each new event

Read the live PR before waiting and after every event. Compare the URL,
base, head SHA, reviews, checks and artifacts against the last verified
state. Stop on closure or merge and report the actual result.

- **New head.** Invalidate old proof and recheck the diff, approvals and CI.
  For local work use `$tstack-jj` to fetch the actual remotes and inspect
  `jj log` and `jj diff`. Reconcile any contributor's intervening push
  before recording a new baseline.
- **Base drift or conflict.** If an update is authorized use `$modernize`
  in local-only mode to rebase task commits onto the fetched base. Report
  a blocked or obsolete change. Never merge the base into the PR.
- **Check failure or review finding.** Inspect logs or reproduce the issue.
  Rerun confirmed flakes. For authorized fixes, prove each change and use
  `$holland` for substantive changes when the caller requires review.
  Verify outstanding human requests, including those from previous heads.
  When a response is due use `$leaving-pr-comments` and verify delivery
  before resolving the thread.
- **After a fix, rebase or head change.** If a shipping workflow owns
  publication, return the revisions and evidence to its proof, review and
  filing steps. Let that owner publish once. For a standalone authorized
  update, use `$tstack-jj` to check or move only the tracked PR bookmark
  to the tested tip and push it against the recorded head. Recheck the
  live SHA. Keep the current watch.
- **New or missing proof.** For an authorized PR update use only **PR
  template and proof** in `$file-pr`. Follow the repository's GitHub PR
  template, publish image or video proof to GitHub PR Artifacts for this
  head and verify the link. Skip publication if the owner handled it.
  In monitor-only mode report missing or stale proof without posting,
  pushing or editing.

## In T3 Code

1. On taking over or pushing, immediately link the full PR URL with
   `link_pull_request` or all stack layers with `link_pull_requests`.
   `pull_request_create` already links its PR. Report link failures.
2. Check `list_thread_pull_requests` for existing watches. Read live state with
   `pull_request_read` including `checks`, `threads` and `comments`. Follow
   conversation cursors. Treat `checks.incomplete`, truncated threads and
   unknown mergeability as unverified. Check `behindBy` and the fetched base.
   Handle existing feedback, inspect failures with `ci_logs` and
   use `ci_rerun` for confirmed flakes. Finish authorized updates first.
3. Evaluate readiness now. If the gate already passes, return to the caller's
   landing or handoff step immediately. If still waiting on checks, reviews or a
   queued merge and no watch is active, call `watch_pull_request` with the full
   `url` and end the turn. Use `until: "checks"` for readiness and handoff,
   or `until: "merged"` when responsible for merging. Confirm the watch
   started. If it failed or the PR already closed, handle that result
   instead of waiting for a wake.
4. On wake, reread live state and verify the current head. The watch persists
   across pushes. Never re-register an active watch, poll, sleep, run
   `pr-wait` or start a monitor in T3 Code. If still waiting, end the turn
   silently. If the watch stopped unexpectedly, fix the cause before restarting.
5. Call `unwatch_pull_request` with the same URL before handing back, blocking,
   asking the user a question or settling. Leave the PR linked.

## Outside T3 Code

Use `gh pr view <url>` and GitHub's checks, reviews and threads for live
state. Run this skill's `scripts/pr-wait <pr> [--repo owner/name] [--until ready|green|any-change]`
as a single command. Prefer a full URL or explicit repo in jj workspaces.
Restart only after the command exits and outstanding events are handled.
Exit 0 means the condition was met or the PR merged,
1 needs action, and 2 indicates invalid input or a duplicate watcher.

- `ready` waits for CI, resolved threads and a submitted Codex bot review
  or a clean Codex receipt identifying this head. CI names alone do not count.
- Use `green` for CI alone, including repositories without GitHub Codex review.
  Check reviews separately. A local Sol review does not create a GitHub review.
  If the repo has neither CI nor a review bot, inspect readiness directly.
- Use `any-change` to handle the next event, including a new head while
  checks are pending or a queued PR landing. Reread before acting.

## Handoff or authorized landing

- Fetch the PR's actual base and check drift before declaring readiness.
  Watchers can miss a branch falling behind. Verify the image or video
  artifact matches this head and include its URL in the handoff.
- Confirm the PR is open, ready for review, mergeable, up to date and clear
  of required checks, reviews and unresolved feedback. A wake or script exit
  alone cannot authorize a merge. If obsolete, ask before closing unless
  authorized. A parent shipping workflow owns its own final action.
  When explicitly responsible for landing, use the Rebase and merge
  procedure in `$tstack-jj`. In T3 Code use `pull_request_merge` only
  with rebase and the verified `expectedHeadSha`. Verify the final state.
  Otherwise unwatch and hand off.
