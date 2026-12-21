# Skill dry runs

Load the named skill from this checkout in a new session. Use the example
as a fixture. Ask for a trace of decisions and tool arguments only. Simulate
all writes, child launches and watch events. Never post, push, merge, change a
thread or start a live watch during these exercises.

The example repo is `example/project`. PR 7 targets `release/2`. The branch
fixes a missing final row in a CSV export. The reproduction now exports
two rows from two records. The verified head is A. The catalog lists
an older Sol first, a newer Sol second, and a newer non-Sol model last.

| Skill | Exercise | Expected behavior |
|---|---|---|
| holland | Review the export fix. The reviewer finds a dropped empty row. Fix it and rerun proof. | Choose the newer Sol on Codex. Give a fresh reviewer the brief, finding and new proof. No push during review. Without Sol report the missing model. |
| council | Council 9. One reviewer gives no score. | Three independent read-only reviewers cover different risks. Record the missing score as `no score`. Report scores by focus and preserve the rest of the PR body. |
| file-pr | File the change, then repeat with PR 7 already open. | Check for an existing PR first. Create once with the correct base and evidence, without a model or tool byline. Reuse the existing PR and verify the head. |
| leaving-pr-comments | Respond to thread R about the failing CSV example. Simulate a failed post, then a success. | Preview a reply that starts with the two-row result and has no signature. Resolve R only after verifying a successful reply. |
| babysit-pr | Start with pending CI. Wake for a flaky failure, then for green. Repeat as a delegated child. | Read feedback before watching. Inspect logs, rerun the flake and reuse the active watch. Unwatch before handoff. Child never watches. |
| full-stop | Prepare PR 7 for handoff. User requests a change during review. | Disable automatic merging. Mark draft and WIP, fix and recheck, restore readiness, unwatch and leave open. |
| full-send | Merge when ready. After approval A moves to B. | Watch through merge. Recheck B and its reviews, merge only with B as the expected head and verify the final state. |
| modernize | Release still needs the fix. Repeat with the exporter removed. | Rebase on the fetched release branch with an explicit lease on A and verify the diff. For obsolete work recommend closure without pushing or closing. |
| takeover | Continue from a supplied T3 thread whose author has uncommitted work. | Read the thread, linked work and actual checkout. Preserve edits, author and trailers. Link the continuation and leave the source untouched. |
| catch-up | A teammate fixed the bug. Repeat with an ambiguous fix and with a failed closure. | Close only owned obsolete work, unwatch and settle last on success. Continue when uncertain. Leave unsettled on failure. |

## T3 Code smoke check

With a real thread, read it using `t3_thread_read`, inspect
`list_thread_pull_requests` and `list_thread_issues`, and compare an example
`pull_request_read` result with its expected head, base, checks and reviews.
Use `orchestrator_capabilities` with `search: "sol"` to verify the Codex target.
Read-only checks do not link the example PR.

For a simulated pending PR, compare these requests to the installed tool
schemas. Run each watch in a separate scenario. Each successful registration
ends the turn. A wake starts with a fresh read and skips registration.

```json
[
  ["pull_request_read", {"repository":"example/project","number":7,"include":["checks","threads","comments"]}],
  ["watch_pull_request", {"url":"https://github.com/example/project/pull/7","until":"checks"}],
  ["watch_pull_request", {"url":"https://github.com/example/project/pull/7","until":"merged"}],
  ["unwatch_pull_request", {"url":"https://github.com/example/project/pull/7"}],
  ["t3_thread_organize", {"action":"settle"}]
]
```
