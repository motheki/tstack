---
name: council
description: Trigger this if the user says 'council'.
---

# Council

Before auditing, address outstanding PR comments, fix known issues, and run
checks (skip fixes to code being replaced).

Run three independent read-only Codex reviewers in parallel on the same diff.
Use the **Reviewer** section and brief from `holland` for each seat, including
latest Sol discovery, native or T3 delegation and fresh rounds. Only the
one-at-a-time rule changes. Request high reasoning effort when available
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
- Fix real bugs and run fresh rounds until all reviewers are satisfied.
  For `council N`, every reviewer must score at least N in the same round.
  A missing score leaves the target unmet. After three rounds or when stuck,
  report any unmet target and open issues.
- Fight scope creep: never add tests or helpers just to chase nits or higher
  scores. If the PR size starts to grow meaningfully from review changes, stop
  immediately and check with the user.

## Reporting

Report all results in the thread. For an owned PR, preserve the existing
description and place the results before the final attribution line. In T3
Code use `pull_request_read` with `include: ["body"]` and `pull_request_update`.
Replace any prior council table. Use the actual model names and scores, e.g.

```markdown
## Council review

Rounds: 2

| Delegate | Round 1 | Round 2 |
| --- | --- | --- |
| Sol (correctness) | 7/10 | 9/10 |
| Sol (integrations) | 8/10 | 10/10 |
| Sol (failure paths) | 7/10 | 9/10 |
```

Write `no score` if a delegate omits one; never invent a score.
