import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check-task-force-ancestor.py"
EXCEPTIONS = ".mob/records/process/task-force-ancestor-exceptions.json"

AUTHOR_ENV = {
    "GIT_AUTHOR_NAME": "Mob",
    "GIT_AUTHOR_EMAIL": "mob@example.com",
    "GIT_COMMITTER_NAME": "Mob",
    "GIT_COMMITTER_EMAIL": "mob@example.com",
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
}

WORK = "tests/test_example.py"
ROSTER = ".mob/records/548/task-force.md"


class TaskForceAncestorTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.tmp = Path(temporary.name).resolve()
        self.repo = self.tmp / "repo"
        self.repo.mkdir()
        self.clock = 0
        self.git("init", "-q", "-b", "main")

    def git(self, *args):
        env = dict(os.environ)
        env.update(AUTHOR_ENV)
        self.clock += 1
        stamp = "2026-11-%02dT12:00:00Z" % self.clock
        env["GIT_AUTHOR_DATE"] = stamp
        env["GIT_COMMITTER_DATE"] = stamp
        done = subprocess.run(
            ["git", "-C", str(self.repo), *args],
            env=env,
            text=True,
            capture_output=True,
            check=False,
        )
        if done.returncode != 0:
            raise RuntimeError("git %s failed: %s" % (" ".join(args), done.stderr))
        return done.stdout.rstrip("\n")

    def write(self, rel, text):
        path = self.repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return path

    def commit(self, *rels, message="commit"):
        self.git("add", "--", *rels)
        env = dict(os.environ)
        env.update(AUTHOR_ENV)
        self.clock += 1
        stamp = "2026-11-%02dT12:00:00Z" % self.clock
        env["GIT_AUTHOR_DATE"] = stamp
        env["GIT_COMMITTER_DATE"] = stamp
        done = subprocess.run(
            ["git", "-C", str(self.repo), "commit", "-q", "-m", message],
            env=env,
            text=True,
            capture_output=True,
            check=False,
        )
        if done.returncode != 0:
            raise RuntimeError("commit failed: %s" % done.stderr)
        return self.git("rev-parse", "HEAD")

    def run_check(self, *extra):
        args = [sys.executable, str(SCRIPT), "--repo", str(self.repo), "--card", "548"]
        args += list(extra)
        return subprocess.run(args, text=True, capture_output=True, check=False, cwd=str(self.tmp))

    def assert_fails_with(self, done, stderr_line):
        self.assertEqual(done.returncode, 1, "stdout=%r stderr=%r" % (done.stdout, done.stderr))
        self.assertEqual(done.stdout, "")
        self.assertEqual(done.stderr.splitlines(), [stderr_line])

    def assert_passes_with(self, done, stdout_line):
        self.assertEqual(done.returncode, 0, "stdout=%r stderr=%r" % (done.stdout, done.stderr))
        self.assertEqual(done.stdout.splitlines(), [stdout_line])
        self.assertEqual(done.stderr, "")

    def test_same_commit_roster_and_work_exits_1(self):
        # Given a repository whose first Card 548 commit adds both task-force.md and a test
        self.write(ROSTER, "# roster\n")
        self.write(WORK, "# Given a fallback\n# When classified\n# Then it skips sonnet\n")
        sha = self.commit(ROSTER, WORK, message="Card 548 RED: tests")
        short = sha[:7]
        # When the history check runs
        done = self.run_check()
        # Then it exits 1 naming the same-commit work sha
        self.assert_fails_with(
            done,
            "Card 548: task-force.md was committed in the same commit as first work (%s)" % short,
        )

    def test_recorded_exception_for_same_commit_exits_0(self):
        # Given the same-commit history and a recorded exception for that work sha
        self.write(ROSTER, "# roster\n")
        self.write(WORK, "# test\n")
        sha = self.commit(ROSTER, WORK, message="Card 548 RED: tests")
        short = sha[:7]
        self.write(
            EXCEPTIONS,
            json.dumps({
                "schema": 1,
                "exceptions": [{
                    "card": 548,
                    "first_work": short,
                    "reason": "history is never rewritten (D302)",
                }],
            }) + "\n",
        )
        self.commit(EXCEPTIONS, message="record exception")
        # When the history check runs
        done = self.run_check()
        # Then it exits 0 naming the recorded exception
        self.assert_passes_with(
            done,
            "Card 548: recorded exception for %s (task-force.md was not an ancestor of first work)" % short,
        )

    def test_roster_in_an_ancestor_commit_then_work_exits_0(self):
        # Given task-force.md committed first, then a later work commit
        self.write(ROSTER, "# roster\n")
        self.commit(ROSTER, message="Card 548 kickoff record")
        self.write(WORK, "# test\n")
        self.commit(WORK, message="Card 548 RED: tests")
        # When the history check runs
        done = self.run_check()
        # Then it exits 0
        self.assert_passes_with(done, "Card 548: task-force.md committed before first work")

    def test_roster_only_no_work_yet_exits_0(self):
        # Given only the task-force record committed
        self.write(ROSTER, "# roster\n")
        self.commit(ROSTER, message="Card 548 kickoff record")
        # When the history check runs
        done = self.run_check()
        # Then it exits 0: roster is in place and work has not started
        self.assert_passes_with(done, "Card 548: task-force.md committed; no work commit yet")

    def test_index_refuses_work_staged_with_new_roster(self):
        # Given an empty HEAD, with task-force.md and a test staged together
        self.write("README.md", "base\n")
        self.commit("README.md", message="base")
        self.write(ROSTER, "# roster\n")
        self.write(WORK, "# test\n")
        self.git("add", "--", ROSTER, WORK)
        # When the index check runs
        done = self.run_check("--index")
        # Then it exits 1: first work cannot share the commit with the roster
        self.assert_fails_with(
            done,
            "Card 548: task-force.md is staged in the same index as first work",
        )

    def test_index_refuses_work_when_roster_is_not_in_HEAD(self):
        # Given HEAD with no task-force.md, and only a test staged
        self.write("README.md", "base\n")
        self.commit("README.md", message="base")
        self.write(WORK, "# test\n")
        self.git("add", "--", WORK)
        # When the index check runs
        done = self.run_check("--index")
        # Then it exits 1
        self.assert_fails_with(
            done,
            "Card 548: first work is staged but task-force.md is not in HEAD",
        )

    def test_index_allows_work_when_roster_is_already_in_HEAD(self):
        # Given task-force.md already committed, and a test staged
        self.write(ROSTER, "# roster\n")
        self.commit(ROSTER, message="Card 548 kickoff record")
        self.write(WORK, "# test\n")
        self.git("add", "--", WORK)
        # When the index check runs
        done = self.run_check("--index")
        # Then it exits 0: the roster is already an ancestor of the coming commit
        self.assert_passes_with(done, "Card 548: task-force.md is in HEAD before staged work")

    def test_index_allows_roster_alone(self):
        # Given HEAD with no roster, and only task-force.md staged
        self.write("README.md", "base\n")
        self.commit("README.md", message="base")
        self.write(ROSTER, "# roster\n")
        self.git("add", "--", ROSTER)
        # When the index check runs
        done = self.run_check("--index")
        # Then it exits 0: committing the roster first is the required order
        self.assert_passes_with(done, "Card 548: task-force.md staged; no work staged")

    def test_exception_does_not_waive_the_index_check(self):
        # Given an exception file for card 548 and work staged without a roster in HEAD
        self.write("README.md", "base\n")
        self.commit("README.md", message="base")
        self.write(
            EXCEPTIONS,
            json.dumps({
                "schema": 1,
                "exceptions": [{"card": 548, "first_work": "deadbeef", "reason": "old"}],
            }) + "\n",
        )
        self.commit(EXCEPTIONS, message="exception")
        self.write(WORK, "# test\n")
        self.git("add", "--", WORK)
        # When the index check runs
        done = self.run_check("--index")
        # Then the exception does not apply: new same-order slips are still refused
        self.assert_fails_with(
            done,
            "Card 548: first work is staged but task-force.md is not in HEAD",
        )


if __name__ == "__main__":
    unittest.main()
