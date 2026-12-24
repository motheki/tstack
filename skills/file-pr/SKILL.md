---
name: file-pr
description: >-
  Open or update a GitHub pull request when asked to file a PR or when a
  shipping workflow has a verified change. Follow the repository template
  and publish image or video proof in PR Artifacts. For proof-only requests,
  update evidence on the specified existing PR without filing or watching.
---

# File PR

When another skill needs only the **PR template and proof** procedure, use
that section within the caller's permissions and return. Do not push, create
a PR, change readiness, start a watch or edit unrelated fields in that mode.

## Prepare the change

1. Identify the target repository and base, source repository and head
   branch. Look for an existing PR matching all four with `pull_request_list`
   and `pull_request_read` in T3 Code or `gh pr list` and `gh pr view` with
   explicit repository and PR arguments elsewhere. Keep the caller's saved
   pre-update remote SHA separate from the tested tip SHA. Compare the
   former with the live head before fetching. If no caller supplied one,
   record the initial live head. Reconcile unexpected changes before
   continuing. Never replace the saved SHA simply because a fetch saw a push.
2. For local work use `$tstack-jj` to fetch, inspect the full diff from the
   fork point and identify the exact tested commit. Check the title against
   repo conventions, recent merged PRs and `jj log`. Describe the outcome
   concisely, for example `fix: keep the last row in CSV exports`.
3. If the base moved and an update is in scope, use `$modernize` in
   local-only mode to rebase the task commits onto the fetched base.
   If the tested commit ID changes, even with an identical patch, rerun
   proof and return to the caller for any required review before publishing.
   Prepare the template and capture proof below. Use `$tstack-jj` to create
   or move only the PR bookmark to the verified tip and push that bookmark.
   Verify the remote SHA. Stop on divergence. Skip the push if already up
   to date. Filing never authorizes merging.

## PR template and proof

### Follow the target repository's GitHub PR template

- Before creating or editing a body, read repository guidance and check the
  target repository's default branch, even when targeting a release branch
  or filing from a fork. Inspect GitHub's templates with
  `gh repo view <owner/repo> --json defaultBranchRef,pullRequestTemplates`
  or use `jj file list -r <default>@<remote>` and
  `jj file show -r <default>@<remote> <path>` after fetching.
  Check `.github/`, the root and `docs/` for
  `pull_request_template.md` and `PULL_REQUEST_TEMPLATE/` variants regardless
  of case. Honor a template supplied by GitHub or selected by the user.
  With multiple choices, follow repo guidance and match the change type.
- Keep the chosen headings, order, prompts and checklist. Fill in the
  problem, solution, issue links and verification where requested. Mark
  only verified items complete. On updates reread the live body and merge
  edits in place, preserving human text, credits, checkboxes and other
  sections. Use the template's evidence field for the artifact link.
- If there is no template, lead with the user's problem, briefly explain
  the fix and add a Verification section. Include the actual scenario or
  command and observed result. If temporary tests were removed and none
  kept, say `Tests kept: none`.
- In all cases check the title, body, quotes and media for secrets, private
  details and generated attribution before publishing.

### Publish proof to GitHub PR Artifacts

1. Capture a real screenshot or short video of the behavior on the tested
   commit. Show before and after when useful. For a nonvisual change capture
   the relevant test, terminal output or rendered result. Inspect and redact
   the media. Keep it and the Markdown report outside the checkout.
2. Once the PR exists, reread its head and compare it to the full tested
   commit SHA. On a mismatch, recheck the diff and rerun proof first.
   Check ownership and existing versions. Reuse verified media for that
   exact head and scenario. Set `report_name` to an unused name such as
   `verification` or the name of your own report for this PR.
   For missing or stale proof, publish a Markdown report
   describing the scenario and result with the image or video attached.
3. Use a supported GitHub PR Artifacts integration or the
   [gh-pr-artifact extension](https://github.com/github/gh-pr-artifact).
   With the extension, run from the capture directory. Reference the image
   in `report.md` as `![Two exported rows](./result.png)` or attach a video
   such as `./demo.mp4`. Repeat `--attach` for each file.

   ```bash
   gh pr-artifact list "$pr_url" --commit all --json number,name,creator,commitOid,url
   gh pr-artifact publish "$pr_url" --name "$report_name" --commit "$tested_sha" \
     --body-file report.md --attach ./result.png
   gh pr-artifact view "$pr_url" "$artifact_number" --json commitOid,body,url
   ```

4. Use the returned artifact number. Verify the live head, `commitOid`,
   uploaded media and reviewer-accessible URL in the PR's **Artifacts** tab.
   Update your own report by the same name after renewed proof. Never
   overwrite another contributor's evidence. Link the verified artifact
   in the PR body when authorized and include it in the handoff.
5. A local path, comment, body attachment or Actions run alone does not
   satisfy this requirement. If capture, upload or verification fails,
   check for partial success before retrying. Keep safe local evidence,
   report the specific gap and leave proof incomplete. Never claim readiness
   or merge based on missing or stale proof.

## Create or update

- In T3 Code use `pull_request_create` with the explicit, already-pushed
  head, intended base, title, body and `draft: false` when ready. Avoid a
  second implicit push. If the tool cannot target that head safely, use
  the CLI path. Treat `created: false` as an existing PR. Use
  `pull_request_update` for authorized metadata edits.
- Outside T3 Code use `gh pr create -R <owner/repo> --base <base> --head
  <head> --title <title> --body-file <file>`. Qualify fork heads as needed.
  For an existing PR use `gh pr edit <url> --body-file <file>`. If GraphQL
  is rate limited, check for an existing PR again via REST before using
  `gh api repos/<owner>/<repo>/pulls -f title=... -f head=... -f base=... -F body=@<file>`.
- In T3 Code `pull_request_create` links its PR. Immediately link any other
  creation, takeover or push to an existing PR by full URL with
  `link_pull_request` or `link_pull_requests` for a stack. Report failures.
  Use `link_issue` for issues taken on or filed. Skip read-only examples.
- Verify each URL, base and `headSha` against the tested commit. Complete
  **Publish proof to GitHub PR Artifacts** above, then reread the final
  body and head. Preserve existing draft or WIP state unless the caller
  requested a transition.

## After publication

Return the PR URL, head SHA and proof link to the caller. If monitoring was
requested or remaining work depends on CI or reviews, hand off once to
`$babysit-pr` unless the caller already owns that step. When an authorized
follow-up comment or reply is needed, use `$leaving-pr-comments`. Filing
alone requires neither a comment nor a watch.
