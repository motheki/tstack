"""Exercise the installed-style CLI against scripted GitHub responses."""

import io
import json
import runpy
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "skills/babysit-pr/scripts/pr-wait"
HEAD = "abcd123" + "4" * 33
URL = "https://github.com/example/project/pull/7"


def review(head=HEAD, login="chatgpt-codex-connector", kind="Bot", state="COMMENTED"):
    return dict(id="r", body="review", url=URL, state=state, commit={"oid": head},
                author={"login": login, "__typename": kind})


def snapshot(checks=None, reviews=(), comments=(), threads=(), **fields):
    pr = dict(url=URL, headRefOid=HEAD, baseRefName="main", state="OPEN",
              isDraft=False, reviewDecision=None, mergeStateStatus="CLEAN",
              author={"login": "author"}, baseRef={"target": {"oid": "base"}},
              reviews={"nodes": reviews}, comments={"nodes": comments},
              reviewThreads={"nodes": threads, "pageInfo": {"hasPreviousPage": False}})
    pr.update(fields)
    return pr, {"test": "pass"} if checks is None else checks


class WatcherTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)

    def watch(self, *frames, until="ready", required="", code=0, target=URL, live_heads=None):
        polls = iter(frames)
        checks = {}
        pr = {}

        def run(args, **kwargs):
            nonlocal checks, pr
            self.assertEqual(args[0], "gh")
            cmd = args[1:3]
            if cmd == ["pr", "view"]:
                data = '{"number":7}'
            elif cmd == ["api", "graphql"]:
                pr, checks = next(polls)  # An unexpected extra poll fails the test.
                data = json.dumps({"data": {"repository": {"pullRequest": pr},
                                             "viewer": {"login": "viewer"}}})
            elif cmd == ["pr", "checks"]:
                data = json.dumps([dict(name=k, bucket=v, link=URL) for k, v in checks.items()])
            elif cmd == ["api", "repos/example/project/pulls/7"]:
                head = next(live_heads) if live_heads else pr["headRefOid"]
                data = f"open\t{head}\t{pr['baseRefName']}\tbase"
            elif cmd[0] == "api" and "/compare/" in cmd[1]:
                data = "0"
            elif cmd[0] == "api" and "/branches/" in cmd[1]:
                data = "" if "/rules/" in cmd[1] else required
                self.assertNotIn("/protection/", cmd[1])
            else:
                self.fail(args)
            return subprocess.CompletedProcess(args, 0, data, "")

        out = io.StringIO()
        with (patch.object(Path, "home", return_value=self.home),
              patch.object(sys, "argv", [str(SCRIPT), target, "--until", until]),
              patch("subprocess.run", run), patch("time.sleep"),
              redirect_stdout(out), redirect_stderr(io.StringIO()),
              self.assertRaises(SystemExit) as exc):
            runpy.run_path(str(SCRIPT), run_name="__main__")
        self.assertEqual(exc.exception.code, code, out.getvalue())
        self.assertIsNone(next(polls, None), "stopped before the final event")
        return out.getvalue()

    def test_only_current_codex_review_counts(self):
        stale = [review("old"), review(kind="User"), review(login="other-bot"),
                 review(state="DISMISSED"), review(state="PENDING")]
        out = self.watch(snapshot(), snapshot(reviews=stale),
                         snapshot(reviews=[review(login="chatgpt-codex-connector[bot]")]))
        self.assertIn("ready on abcd123", out)

    def test_new_head_requires_two_fresh_snapshots(self):
        self.watch(snapshot(headRefOid="old"), snapshot(), snapshot(), until="green")

    def test_push_between_review_and_ci_reads(self):
        old = snapshot(reviews=[review()])
        new = snapshot(headRefOid="b" * 40, reviews=[review("b" * 40)])
        self.watch(old, old, new, new, live_heads=iter([HEAD, "b" * 40, "b" * 40]))

    def test_push_during_checks_finished_notification(self):
        pending = snapshot({"test": "pending"})
        new = snapshot(headRefOid="b" * 40)
        out = self.watch(pending, snapshot(), snapshot(), new, new,
                         until="any-change", live_heads=iter(["b" * 40] * 2))
        self.assertIn("checks finished on bbbbbbb", out)

    def test_required_check_must_appear(self):
        ok = snapshot({"build": "pass", "optional": "fail"})
        self.watch(snapshot(), snapshot(), ok, ok, required="build", until="green")

    def test_passing_job_cannot_impersonate_reviewer(self):
        for name in ("Codex", "Codex Review"):
            jobs = {name: "pass"}
            self.watch(snapshot(jobs), snapshot(jobs), snapshot(jobs, reviews=[review()]))

    def test_empty_checks_cannot_preempt_ci(self):
        self.watch(snapshot({}), snapshot({}), snapshot(), snapshot(), until="green")

    def test_no_ci_with_current_review(self):
        ok = snapshot({}, reviews=[review()])
        self.watch(ok, ok)

    def test_codex_named_ci_is_still_ci(self):
        self.watch(snapshot({"codex tests": "fail"}), code=1)

    def test_failed_review_jobs_do_not_count(self):
        for state in ("fail", "cancel"):
            with self.subTest(state=state):
                self.watch(snapshot({"Codex Review": state}, reviews=[review()]), code=1)

    def test_merge_blockers(self):
        for fields in [dict(isDraft=True), dict(reviewDecision="CHANGES_REQUESTED"),
                       dict(mergeStateStatus="BEHIND"), dict(mergeStateStatus="DIRTY")]:
            with self.subTest(fields=fields):
                self.watch(snapshot(**fields), code=1)

    def test_unresolved_thread(self):
        thread = dict(isResolved=False, path="a", line=2, comments={"nodes": [review()]})
        blocked = snapshot(reviews=[review()], threads=[thread])
        self.assertIn("unresolved", self.watch(blocked, code=1))

    def test_merged_and_closed(self):
        self.watch(snapshot(state="MERGED"))
        self.watch(snapshot(state="CLOSED"), code=1)

    def test_summary_edits_and_restart(self):
        def summary(text):
            return snapshot(comments=[dict(review(), body=text)])

        receipt = ("<!-- codex-review-receipt:v1 -->\n\n"
                   "Codex Review: Didn't find any major issues.\n\n"
                   "**Reviewed commit:** `%s`")
        old = summary(receipt % HEAD[:10])
        self.watch(summary(receipt % "abcd123000"), summary("Starting " + HEAD), old)
        out = self.watch(old, summary(receipt % HEAD), until="any-change")
        self.assertIn("summary changed", out)

    def test_invalid_target(self):
        self.watch(target="not-a-pr", code=2)
