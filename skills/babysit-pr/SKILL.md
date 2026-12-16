---
name: babysit-pr
description: Monitor a pull request through review and CI. Use when the user asks to monitor, watch, or babysit a PR.
---

# Babysit PR

Use one watcher per PR. Only the owning parent thread watches. A delegated
child reports the PR URL, head SHA, checks and reviews to its parent and stops.

## In T3 Code

1. On taking over or pushing, immediately link the full PR URL with
   `link_pull_request` or all stack layers with `link_pull_requests`.
   `pull_request_create` already links its PR. Report link failures.
2. Check `list_thread_pull_requests` for existing watches. Read live state with
   `pull_request_read` including `checks`, `threads` and `comments`. Follow
   conversation cursors. Treat `checks.incomplete`, truncated threads and
   unknown mergeability as unverified. Check `behindBy` and the fetched base.
   Handle existing feedback, inspect failures with `ci_logs` and
   use `ci_rerun` for confirmed flakes. Finish branch updates and pushes first.
3. Evaluate readiness now. If the gate already passes, perform the authorized
   merge or handoff immediately. If still waiting on checks, reviews or a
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

Run this skill's `scripts/pr-wait <pr> [--repo owner/name] [--until ready|green|any-change]`
as a single command. Prefer a full URL when outside the checkout. Restart after
handling actionable events. Exit 0 means the condition was met or the PR merged,
1 needs action, and 2 indicates invalid input or a duplicate watcher.

- `ready` waits for CI, resolved threads and a submitted Codex bot review
  or a clean Codex receipt identifying this head. CI names alone do not count.
- Use `green` for CI alone, including repositories without GitHub Codex review.
  Check reviews separately. A local Sol review does not create a GitHub review.
  If the repo has neither CI nor a review bot, inspect readiness directly.
- `any-change` stops on the next event.

## Reviews and merge

- Verify findings against the current code, including outstanding human
  requests from earlier pushes. Respond with evidence before resolving
  threads (`leaving-pr-comments`). Keep fixes small and prove each one.
- Fetch the PR's actual base and check drift before declaring readiness.
  Watchers can miss a branch falling behind. Rebase when authorized and
  necessary, then repeat verification on the new head.
- Confirm the PR is open, ready for review, mergeable, up to date and clear
  of required checks, reviews and unresolved feedback. A wake or script exit
  alone cannot authorize a merge. If obsolete, ask before closing unless
  authorized. Merge only when explicitly asked, using `pull_request_merge`
  with the verified `expectedHeadSha` in T3 Code. Otherwise unwatch and hand off.
