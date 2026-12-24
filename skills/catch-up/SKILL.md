---
name: catch-up
description: >-
  When the user says "catch up" or "catch me up" on an old task, verify
  what still matters, refresh viable work with jj or retire clearly
  obsolete work owned by the thread, and summarize the next step.
---

# Catch Up

Get the user back into flow on an old thread with minimal cognitive load, or
clear it out if the work is no longer needed.

A "catch up" request covers this thread's own PRs and issues, the teammate
handoff, a guarded jj rebase and push of owned work, task resource cleanup
and settling on Drop. Never merge or close a teammate's PR. When a closure
reason or teammate handoff requires a GitHub comment, use `$leaving-pr-comments`.

## 1. Check if the work is still needed

In T3 Code read any supplied thread ID with `t3_thread_read` and use its
`link` verbatim. Recover context with `list_thread_pull_requests` and
`list_thread_issues` for the target thread. Confirm ownership from the
history. A linked item alone does not establish ownership. Verify live state
with `pull_request_read` and `read_issue`. Use `pull_request_list` for related
work, `pull_request_update` for authorized closures, and `set_issue_state`
for obsolete issues. After a push immediately `link_pull_request` by full
URL or `link_pull_requests` for all layers. Report link failures.

Use `$tstack-jj` to check `jj status` and fetch the actual remotes with
`jj git fetch --remote <remote>`. Check live GitHub, the current default
branch and the PR's target base.

- Was our PR already merged or closed?
- Does the problem still exist on the default branch (not fixed, removed, or
  obsoleted by newer architecture)?
- Is a core teammate already further along (merged fix or further-along open
  PR)?
- Is it still significant enough to deserve the user's attention?

Choose **DROP** only when the evidence is clear. Choose **CONTINUE** when the
work is still needed or when dropping is a borderline call.

## 2A. DROP — close, notify, clean up, settle

1. **Close** this thread's open PRs and obsolete issues we opened,
   with a one-line reason. If closing in favor of a teammate's *open* PR, leave
   the shared bug/feature issue open for their PR to close.
2. **Notify the teammate** if closing in favor of their open PR. Comment there
   saying ours (link it) was closed in favor of theirs and asking them to let
   the user know directly if theirs won't merge.
3. **Stop task-started processes and resources** (dev servers,
   watchers, tunnels, preview processes, temp databases/branches) strictly by
   recorded handle (task ID, PID after checking its command line, DB/branch
   name) — never by port, process name, or pattern. Leave shared data,
   unhandled items and user-owned jj changes untouched and note
   them. In T3 Code, call `unwatch_pull_request` if watching.
4. **Settle** only if every close and comment succeeded. Call `t3_thread_organize`
   with `action: "settle"` as your last tool call in T3 Code. Omit `threadId`
   for this thread. Only target another thread when explicitly requested.
   Post a brief receipt. On any failure, report the blocker and leave the
   thread unsettled.

## 2B. CONTINUE — modernize and ELI5

1. **Refresh viable work.** Only on CONTINUE, use `$modernize` to assess
   base drift and implementation fit. For REWORK or CLOSE stop before
   pushing and explain the smallest rewrite or reason to retire the work.
   - For an owned PR let `$modernize` rebase the task commits, move only
     that PR bookmark if needed and push it against the recorded head SHA.
     Verify it followed the repository's GitHub PR template and used `$file-pr` to
     add image or video proof to GitHub PR Artifacts for the new head.
     Include the verified link or report the gap. Do not file another PR.
   - With no PR use local-only mode. Rebase only isolated task changes.
     Leave user edits alone. For unowned work use assessment only.
2. **Summarize the work.** Unwatch before handoff. Leave the thread unsettled and summarize
   in plain English so the user can scan it in 15 seconds.
   - Explain the problem and why it still matters in one sentence.
   - Link the PR or issue and describe progress, rebase status and live CI
     and review results.
   - List actual blockers or remaining work in 1–3 bullets.
   - Recommend one concrete action or decision.
