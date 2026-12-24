---
name: council
description: >-
  Run three independent, parallel reviews of one change when asked for
  "council" or "council N". Report scores and whether every reviewer met
  the requested threshold in the same round.
---

# Council

On a council request, use `$tstack-jj` to inspect `jj status` and the
task's diff. Check outstanding PR feedback and run relevant checks. Fix
known issues within scope before the round, skipping code being replaced.
Use `$leaving-pr-comments` only for authorized GitHub responses. In a
read-only review, report findings without editing or posting. Leave
bookmarks to the publishing workflow. If the owner rebases the commits
during a round, discard stale scores and review the new tip together.

Run three independent read-only Codex reviewers in parallel on the same diff.
Use only the reviewer setup, scope and brief from `$holland` for each seat,
including latest Sol discovery and native or T3 delegation. Pin all three
to the same jj commit IDs each round. The council parent runs the rounds.
Do not start three separate fix loops. Request high reasoning effort when available
(`target.options.reasoningEffort` for T3 if advertised). Honor explicit model
choices. Give each reviewer a distinct focus and no other reviewer's answers.

1. Reproduce the original problem and check correctness.
2. Check callers, integrations and compatibility.
3. Check failure paths and whether the proof covers the change.

For code reviews or `council N`, ask each delegate for a score out of 10. Tell
them to flag low-value or redundant tests and not deduct points for missing
permanent tests on narrow fixes or UI polish when proof is provided.

## Running rounds

- Verify each delegate's findings against the code as results arrive, but do
  not edit files until all delegates finish the round.
- After substantive fixes, rerun checks and start a fresh round. Continue
  for unresolved findings or an unmet score target when actionable.
  For `council N`, every reviewer must score at least N in the same round.
  A missing score leaves the target unmet. After three rounds or when stuck,
  report any unmet target and open issues.
- Never add tests or helpers just to chase nits or higher scores.
  If the PR size starts to grow meaningfully from review changes, stop
  immediately and check with the user.

## Reporting

Report all results in the thread. When authorized to update an owned PR,
use only **PR template and proof** in `$file-pr`. Follow the repository's
GitHub PR template and publish image or video proof to GitHub PR Artifacts
for the verified head. If the reviewed fixes are still local, return the
results to the owner for publication after push. Update the prior council
table in place or add results in the appropriate section with the artifact
link, preserving the rest of the description.
In T3 Code use `pull_request_read` with `include: ["body"]` and
`pull_request_update`. Report actual scores by review focus, e.g.

```markdown
## Council review

Rounds: 2

| Focus | Round 1 | Round 2 |
| --- | --- | --- |
| Correctness | 7/10 | 9/10 |
| Integrations | 8/10 | 10/10 |
| Failure paths | 7/10 | 9/10 |
```

Write `no score` if a delegate omits one.
