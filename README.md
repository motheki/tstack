# tstack

Codex skills for reviewing changes, shipping pull requests and picking up old
work. This fork of [t3dotgg/tstack](https://github.com/t3dotgg/tstack) uses
the newest available OpenAI Sol for independent reviews. It works in Codex
and uses native [T3 Code](https://github.com/pingdotgg/t3code) tools when available.

## Skills

| Skill | Example request | Result |
|---|---|---|
| `tstack-jj` | “Rebase these changes with jj” | Replays the task commits onto the target base and checks the PR bookmark. |
| `holland` | “Holland this diff” or “Sol loop” | One Sol reviewer checks the change and rechecks substantive fixes. |
| `council` | “Council 9” | Three independent Sol reviewers score correctness, integrations and failure handling. |
| `file-pr` | “File a PR” | Uses the repository template and publishes image or video proof to PR Artifacts. |
| `babysit-pr` | “Babysit PR 7” | Monitors checks, reviews and head changes, then verifies proof before handoff. |
| `full-stop` | “Fix the bug, full stop” | Proves, reviews, files and watches the PR. Leaves it open for you to merge. |
| `full-send` | “Fix the bug, full send” | Authorizes Rebase and merge once the verified head clears every gate. |
| `takeover` | “Take over this thread” | Finishes a branch, PR or thread while preserving contributor credit. |
| `modernize` | “Modernize PR 7” | Checks whether an old change still fits before rebasing or recommending rework or closure. |
| `catch-up` | “Catch me up” | Refreshes useful work or cleans up clearly obsolete work owned by this thread. |
| `leaving-pr-comments` | “Reply to this review” | Formats and verifies comments written on your behalf. |

## Install

Install [Jujutsu](https://docs.jj-vcs.dev/) and keep the skills together.
They use `$tstack-jj` for local work. Each skill has an `agents/openai.yaml`
with its display name, description and example prompt.

```bash
jj git clone https://github.com/motheki/tstack
mkdir -p ~/.agents/skills
cp -R tstack/skills/* ~/.agents/skills/
```

Keep just one installed copy of each skill. If upgrading from
`~/.codex/skills`, update that directory instead of installing duplicates.
Start a new session to pick up changes.

## Shipping a change

1. Rebase the task commits onto the fetched target base. Verify the diff
   and run `$holland` after proof. Keep the individual commits linear.
2. On approval `$file-pr` creates or moves only the PR bookmark to the
   tested tip. It follows the target repository's
   [PR template](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository)
   and links a screenshot or video in [GitHub PR Artifacts](https://docs.github.com/en/pull-requests/reference/pull-request-artifacts)
   for that exact commit. Use an integration with PR artifact uploads or
   install the [GitHub CLI extension](https://github.com/github/gh-pr-artifact)
   with `gh extension install github/gh-pr-artifact`. Check preview access
   and write permissions if publication fails.
3. When monitoring is part of the task, `$babysit-pr` handles new events.
   A changed head requires fresh proof. `$full-stop` leaves the PR open.
   `$full-send` uses GitHub's Rebase and merge and reports a blocker if
   the repository prevents it.

Review, comment and monitoring requests keep their own permissions.
They can check a PR's template and artifacts without opening a PR,
moving a bookmark or starting a shipping workflow.

## Review and monitoring

- Use a Codex session with subagents and access to Sol. Reviewers check the
  live catalog each time they select a model. The parent can run a different
  model. If Sol is unavailable, the skill reports that instead of substituting
  another model.
- In T3 Code the owning thread links PRs, handles existing feedback, then
  watches for new events. It wakes for CI and review updates and stops
  watching before handoff. Reviewers never start watches.
- Outside T3 Code, use an authenticated [GitHub CLI](https://cli.github.com)
  and Python 3.10+ on macOS or Linux. The fallback watcher defaults to
  `--until ready`, which requires evidence of a [GitHub Codex review](https://developers.openai.com/codex/integrations/github/)
  on the current commit. A local Sol review does not post to GitHub. If your
  repository has no Codex review bot, use `--until green` and verify reviews
  separately. Use `--until any-change` to wake on individual events such
  as a new head with pending CI. No watcher mode grants merge permission.

## Test

From this checkout run `python3 -B -m unittest discover -s tests -v` for
offline watcher tests. [Skill examples](tests/scenarios.md) cover Codex and
T3 Code workflows without changing a real PR.

## License

[MIT](LICENSE)
