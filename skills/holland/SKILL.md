---
name: holland
description: >-
  Run one independent reviewer per round for "holland", "sol loop" or
  "sol-loop", or when a shipping workflow needs review of a verified diff
  or substantive fix. Recheck changed behavior and open findings.
---

# Holland

Have an independent Codex reviewer check the change before or after opening a PR.
Keep fixes focused. Stop if review changes start growing the PR meaningfully.
When a parent workflow owns publication, return the verdict and proof to
that caller. A review by itself grants no push, comment or watch permission.
Keep reviewers read-only. If the owner rebases the commits onto a new
base, refresh the review scope and discard stale verdicts. In read-only
mode report findings to the caller without editing files or moving bookmarks.

## Reviewer

Use the newest Sol model offered by Codex unless the user names another model.
Choose by version among available Sol models, not by catalog order, the parent
model, or the newest GPT overall. Report an unavailable target instead of silently
switching models. Use one read-only reviewer at a time.

- For a native Codex child, check the live model list (e.g. `list_agent_models`).
  Pass the exact model ID to `spawn_agent` with `fork_turns: "none"` and the
  complete brief. Wait for its result.
- In T3 Code use native delegation when it supports the requested model and
  settings. When T3 delegation is needed, call `orchestrator_capabilities`
  once per thread before the first `delegate_task`. Use `search: "sol"`
  for the default review or search for the requested override. Select a runnable
  provider for that target (Codex for Sol). Send `role: "review"`, the brief as
  `task`, and set `target.providerInstanceId` and `target.model` to the
  selected provider instance ID and model ID.
  Use the shared jj workspace so the reviewed snapshot is visible. Follow the
  returned `next` instruction. Never poll or use `t3_thread_send` for a recheck.
- Reviewers must never launch children or watch PRs. The parent owns pushes,
  links and watches. For an existing PR confirm the base and head with
  `pull_request_read` in T3 Code or `gh pr view <url>` elsewhere.

## Budget

- Up to 3 rounds (up to 5 for security, auth, permissions, data loss, or
  concurrency, or if the user asks).
- Stop early if a round only has nits, or if your edits are only docs,
  comments, formatting, or deleting redundant tests.

## 1. Scope

Use `$tstack-jj` to inspect `jj status`, snapshot the task tip and exclude
unrelated edits. Clarify overlapping changes before editing. For a PR,
fetch the actual base and resolve `fork_point(<base>@<remote> | <tip>)`.
For a single working change use `jj diff -r @`. Run checks, record the
full commit IDs and capture `jj diff --stat --from <fork> --to <tip>`
or `jj diff --stat -r <tip>` for one change. Give the reviewer pinned
revisions, even if the working copy moves.

## 2. Review brief

Use the following brief for the first round.

```
Review only. Do not edit, commit, push, comment, watch PRs, or start subagents.
Repo: <abs path>
Scope: <full fork and tip SHAs, or single change SHA>
Read with jj --ignore-working-copy diff --from <fork> --to <tip> [-- <paths>]
For a single change use jj --ignore-working-copy diff -r <tip> [-- <paths>]
Intent: <1-2 sentences>
Out of scope: <scope>
Checks: <results, including missing or pre-existing failures>

Read surrounding code. Find real bugs, broken callers, or mismatches with intent.
Skip style unless it hides a bug. Favor the smallest change.
Flag unneeded code, guards, or low-value tests (say whether to delete, trim, or fold).
Do not ask for tests on rare edge cases, UI polish, or nits. Only ask for a test if you name the realistic regression and why existing checks miss it.

Severity: blocker (intent is broken), should (real bug callers will hit), nit (everything else).
Reply format:
VERDICT: APPROVE or CHANGES
S1 [blocker|should|nit] <file>:<line> <issue>. Fix: <suggestion>
```

## 3. Handle findings

Verify each finding and its severity yourself. Rare edge cases, other paths,
or bare "add a test" asks are nits no matter how they are labeled.

- For a verified bug within scope, make the smallest authorized fix and
  prove it works. Keep a permanent test only if it clears the repo's bar.
- When disputing a finding, cite evidence (`file:line`, test or output).
- For nits or unrelated requests, decline in one line and note any follow-up.

Rerun checks and `jj diff --stat` on the updated tip. If the PR grew
meaningfully from review changes, stop and check with the user.

## 4. Follow-up rounds

Run another round only if a blocker or `should` is still open, or if behavior
code changed after the last review.

Start a fresh reviewer each round with the original brief, what you fixed
or disputed (with evidence), and the diff since the last round. Ask the
reviewer to check only open findings and changed code, and mark
each old ID as `resolved` or `still open: <reason>`.

## 5. Finish

- Approve only when the reviewer clears all blockers and `should` items
  on the current diff.
- If stuck or out of rounds, summarize both sides in 2–3 lines each and
  let the user decide. The round limit grants no approval.

Do not push during the loop. If explicitly asked to push after approval,
use `$tstack-jj` to move only the PR bookmark to the verified tip if needed
and push it. Immediately `link_pull_request` by full URL in T3 Code.
For an authorized PR update use only **PR template and proof** in `$file-pr`.
Follow the repository's GitHub PR template, publish image or video proof
to GitHub PR Artifacts for the verified head, and record the rounds and
verdict alongside the proof link without replacing other text. In T3 Code
use `pull_request_update`. For a requested GitHub reply use `$leaving-pr-comments`.

In the user thread report the rounds, model used, diff size before and
after, changes, declined findings and whether you pushed.
