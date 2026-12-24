---
name: leaving-pr-comments
description: >-
  Draft or post a GitHub PR comment, inline finding, review reply or issue
  comment when requested or when an authorized workflow needs a response.
  Verify delivery before resolving a thread.
---

# Leaving PR Comments

Identify the exact issue, PR or review thread and reread the latest context.
For a draft, return the text without posting or resolving. If a claim needs
local verification, use `$tstack-jj` to inspect `jj diff` at the reviewed
commit. If a rebase moved the PR bookmark, recheck the finding and cite
the current head. A comment alone never authorizes rebasing, moving a
bookmark, editing the PR body or merging.

Write top-level comments, inline findings and replies directly.

- Lead with the conclusion.
- Cite the relevant code, behavior, check, or reproduction.
- Keep it concise and avoid filler, canned thanks, or status narration.
- Distinguish verified facts from judgment.

Before posting, preview the final Markdown and check the entire comment,
including quoted text and attachments, for secrets and private details.
Preserve human attribution and omit generated signatures and bylines.

When citing PR proof, follow the repository's GitHub PR template for
evidence requirements. Link the verified image or video in GitHub PR
Artifacts for the relevant head. If publishing proof is authorized and
it is missing, use only **PR template and proof** in `$file-pr` to add it
and verify the link. Otherwise report missing evidence to the owner.
Do not file a PR or edit its description for a comment-only request.

In T3 Code use `pull_request_respond` with `body` and the target PR. For a
reply set `reviewThreadId` to the matching `conversation.reviewThreads[].id`
from `pull_request_read`. Confirm `replied: true` and verify delivery before
a separate `resolved: true` call on that thread. Use
`pull_request_review` for new inline findings and `comment_on_issue` for
issues.

Outside T3 Code use `gh pr comment <url>` or `gh issue comment <url>` for
top-level comments. Use the GitHub review API for inline findings and
replies to the specific thread. A top-level comment cannot resolve it.

After posting, verify the returned URL or reread the posted text.
Resolve a review thread only after its response was posted successfully.
