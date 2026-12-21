---
name: leaving-pr-comments
description: Use whenever leaving comments on GitHub.
---

# Leaving PR Comments

Write top-level comments, inline findings and replies directly:

- Lead with the conclusion.
- Cite the relevant code, behavior, check, or reproduction.
- Keep it concise and avoid filler, canned thanks, or status narration.
- Distinguish verified facts from judgment.

Before posting, preview the final Markdown and check the entire comment,
including quoted text and attachments, for secrets and private details.

In T3 Code use `pull_request_respond` with `body` and the target PR. For a
reply set `reviewThreadId` to the matching `conversation.reviewThreads[].id`
from `pull_request_read`. Confirm `replied: true` and verify delivery before
a separate `resolved: true` call on that thread. Use
`pull_request_review` for new inline findings and `comment_on_issue` for
issues.

After posting, verify the returned URL or reread the posted text.
Resolve a review thread only after its response was posted successfully.
