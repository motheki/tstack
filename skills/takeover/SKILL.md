---
name: takeover
description: >-
  Take over a PR, branch or thread when asked to assume responsibility
  for existing work. Recover intent, preserve human credit, finish and
  verify the continuation, and publish it when requested.
---

# Takeover

Take responsibility for finishing the original goal while preserving the
original contributors' credit. Do not defend an implementation just because
another agent already built it.

Read the source PR, branch, or thread, including review findings and the user's
later corrections. Resolve the handoff to the actual code and current head,
and account for local edits. Use `$tstack-jj` to inspect `jj status`,
`jj log`, `jj diff` and the fetched source and base. Record the original
change IDs, full head SHA and any work that exists only in the source workspace.

In T3 Code read a supplied thread ID with `t3_thread_read` before acting.
Use `t3_thread_list` or `t3_thread_search` if only a title was given. Follow
history cursors for the original request and later corrections. Use the
returned `link` verbatim when referring to the thread. Inspect its
`list_thread_pull_requests` and `list_thread_issues` with the source
`threadId`, then verify live state with `pull_request_read`. Do not change the
source thread or its watches. Immediately `link_pull_request` in this thread
for work taken over in place, or `link_pull_requests` for the entire stack,
using full URLs. Link issues taken on with `link_issue`. A PR consulted only
as background stays unlinked. Report link failures.

For a replacement PR, preserve the source bookmark. Use `jj new <source-tip>`
to build on the original commits or `jj duplicate '<fork>..<source-tip>'
-o <base>` for a separate rebased series. Add fixes in a new change on
the resulting tip. Create a distinct bookmark for a replacement. For an
authorized in-place update, rebase the task commits and move the tracked
PR bookmark to the verified tip if needed. Preserve each layer's bookmark
in a stack. Do not overwrite unrelated work or change the source PR
without authorization.

Preserve human Git authorship and co-author trailers. Credit the original
human contributors in the PR description and link the original PR when there
is one. Keep individual commits and verified identities through the rebase.

Once the continuation is identified, use `$modernize` in local-only mode
to check fit and update it against its intended base. Keep changes focused
on the same goal. Recheck the source PR for improvements before publishing.

Independently verify the original failure and realistic workflows, following
repository guidance and permissions. Green mocked tests do not prove the user
experience works. State what remains unverified.

When the requested finish includes a PR and the continuation is verified,
use `$file-pr` to file or update it following the repository's GitHub PR
template. Add image or video proof to GitHub PR Artifacts for that head
and verify the link. Then hand the PR to `$babysit-pr` once. For requested
replies use `$leaving-pr-comments`. Only land or close a PR when authorized.
For landing follow the rebase method in `$tstack-jj`. Local-only work ends
with a handoff.

Report what you inherited, what you changed, how you verified it, how credit
was preserved, and any remaining decision.
