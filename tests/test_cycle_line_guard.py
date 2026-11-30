"""AC-343: a completed step or push is refused unless its HEAD sha is on cycles.jsonl.

Classes:
  CycleLineRequired            HEAD sha must appear on cycles.jsonl
  CoachVerdictRequired         --require-verdict covers that line in state.json
  GuardResultSaved             --save writes an inspectable result
  PrePushCallsTheGuard         .githooks/pre-push invokes the guard

Temporary repositories are made with tempfile.mkdtemp and left in place
(no test deletes anything).

Run: python -m unittest tests.test_cycle_line_guard
"""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check-cycle-line.py"
HOOK = ROOT / ".githooks" / "pre-push"

AUTHOR_ENV = {
    "GIT_AUTHOR_NAME": "Mob",
    "GIT_AUTHOR_EMAIL": "mob@example.com",
    "GIT_COMMITTER_NAME": "Mob",
    "GIT_COMMITTER_EMAIL": "mob@example.com",
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
}


def git(root, *args):
    env = dict(os.environ)
    env.update(AUTHOR_ENV)
    done = subprocess.run(
        ["git", "-C", str(root), *args],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    if done.returncode != 0:
        raise RuntimeError("git %s failed: %s" % (" ".join(args), done.stderr))
    return done.stdout.rstrip("\n")


def temp_repo(prefix):
    root = Path(tempfile.mkdtemp(prefix=prefix))
    git(root, "init", "-q", "-b", "main")
    git(root, "config", "user.name", "Mob")
    git(root, "config", "user.email", "mob@example.com")
    return root


def commit_empty(root, message="c"):
    git(root, "commit", "-q", "--allow-empty", "-m", message)
    return git(root, "rev-parse", "HEAD")


def write_cycles(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [json.dumps(row, separators=(",", ":")) for row in rows]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def run_guard(root, cycles, *extra, state=None, save=None):
    args = [sys.executable, str(SCRIPT), "--repo", str(root), "--cycles", str(cycles)]
    if state is not None:
        args += ["--state", str(state)]
    if save is not None:
        args += ["--save", str(save)]
    args += list(extra)
    return subprocess.run(args, capture_output=True, text=True, check=False)


class CycleLineRequired(unittest.TestCase):
    def test_head_sha_missing_from_cycles_exits_1(self):
        # Given a repository whose HEAD sha is not on cycles.jsonl
        root = temp_repo("ac343-missing-")
        sha = commit_empty(root, "work")
        cycles = root.parent / "cycles-missing.jsonl"
        write_cycles(cycles, [{
            "ts": "2026-11-30T00:00:00Z",
            "cycle_id": "1-red",
            "card": "1",
            "step": "red",
            "sha": "deadbee",
            "driver": "test",
        }])
        # When the cycle-line guard runs
        done = run_guard(root, cycles)
        # Then it exits 1 naming the missing HEAD sha and writing nothing to stdout
        self.assertEqual(1, done.returncode, "stdout=%r stderr=%r" % (done.stdout, done.stderr))
        self.assertEqual("", done.stdout)
        self.assertIn(sha[:7], done.stderr)
        self.assertIn("is not on cycles.jsonl", done.stderr)

    def test_head_sha_present_exits_0(self):
        # Given a cycles.jsonl row whose sha is HEAD
        root = temp_repo("ac343-present-")
        sha = commit_empty(root, "work")
        cycles = root.parent / "cycles-present.jsonl"
        write_cycles(cycles, [{
            "ts": "2026-11-30T00:00:00Z",
            "cycle_id": "556-fix3",
            "card": "556",
            "step": "green",
            "sha": sha[:7],
            "driver": "test",
        }])
        # When the cycle-line guard runs
        done = run_guard(root, cycles)
        # Then it exits 0 naming the matching line
        self.assertEqual(0, done.returncode, "stdout=%r stderr=%r" % (done.stdout, done.stderr))
        self.assertEqual("", done.stderr)
        self.assertIn(sha[:7], done.stdout)
        self.assertIn("cycles.jsonl line 1", done.stdout)

    def test_short_sha_prefix_matches_full_head(self):
        # Given a cycles row with a 7-character prefix of the full HEAD sha
        root = temp_repo("ac343-prefix-")
        sha = commit_empty(root, "work")
        cycles = root.parent / "cycles-prefix.jsonl"
        write_cycles(cycles, [{
            "ts": "2026-11-30T00:00:00Z",
            "cycle_id": "556-fix3",
            "card": "556",
            "step": "green",
            "sha": sha[:7],
            "driver": "test",
        }])
        # When the guard runs against the full HEAD sha
        done = run_guard(root, cycles)
        # Then the prefix matches
        self.assertEqual(0, done.returncode, "stdout=%r stderr=%r" % (done.stdout, done.stderr))


class CoachVerdictRequired(unittest.TestCase):
    def test_require_verdict_fails_when_line_unaudited(self):
        # Given HEAD on cycles.jsonl line 2 and state.json last_audited_line 1
        root = temp_repo("ac343-unaudited-")
        first = commit_empty(root, "launch")
        sha = commit_empty(root, "fix")
        cycles = root.parent / "cycles-unaudited.jsonl"
        write_cycles(cycles, [
            {"ts": "2026-11-30T00:00:00Z", "cycle_id": "556-launch", "card": "556",
             "step": "rotation", "sha": first[:7], "driver": "test"},
            {"ts": "2026-11-30T00:01:00Z", "cycle_id": "556-fix3", "card": "556",
             "step": "green", "sha": sha[:7], "driver": "test"},
        ])
        state = root.parent / "state-unaudited.json"
        state.write_text(json.dumps({"last_audited_line": 1}), encoding="utf-8")
        # When the guard requires a coach verdict for HEAD
        done = run_guard(root, cycles, "--require-verdict", state=state)
        # Then it exits 1 because line 2 is not covered
        self.assertEqual(1, done.returncode, "stdout=%r stderr=%r" % (done.stdout, done.stderr))
        self.assertIn("coach verdict does not cover", done.stderr)
        self.assertIn(sha[:7], done.stderr)

    def test_require_verdict_passes_when_audited(self):
        # Given HEAD on cycles.jsonl line 2 and state.json last_audited_line 2
        root = temp_repo("ac343-audited-")
        first = commit_empty(root, "launch")
        sha = commit_empty(root, "fix")
        cycles = root.parent / "cycles-audited.jsonl"
        write_cycles(cycles, [
            {"ts": "2026-11-30T00:00:00Z", "cycle_id": "556-launch", "card": "556",
             "step": "rotation", "sha": first[:7], "driver": "test"},
            {"ts": "2026-11-30T00:01:00Z", "cycle_id": "556-fix3", "card": "556",
             "step": "green", "sha": sha[:7], "driver": "test"},
        ])
        state = root.parent / "state-audited.json"
        state.write_text(json.dumps({"last_audited_line": 2}), encoding="utf-8")
        # When the guard requires a coach verdict for HEAD
        done = run_guard(root, cycles, "--require-verdict", state=state)
        # Then it exits 0
        self.assertEqual(0, done.returncode, "stdout=%r stderr=%r" % (done.stdout, done.stderr))
        self.assertIn("coach verdict covers", done.stdout)


class GuardResultSaved(unittest.TestCase):
    def test_save_writes_guard_result(self):
        # Given a matching cycles.jsonl row
        root = temp_repo("ac343-save-")
        sha = commit_empty(root, "work")
        cycles = root.parent / "cycles-save.jsonl"
        write_cycles(cycles, [{
            "ts": "2026-11-30T00:00:00Z",
            "cycle_id": "556-fix3",
            "card": "556",
            "step": "green",
            "sha": sha[:7],
            "driver": "test",
        }])
        saved = root.parent / "guard-last.txt"
        # When the guard runs with --save
        done = run_guard(root, cycles, save=saved)
        # Then the result file holds the exit and the matching line
        self.assertEqual(0, done.returncode, "stdout=%r stderr=%r" % (done.stdout, done.stderr))
        text = saved.read_text(encoding="utf-8")
        self.assertIn("exit=0", text)
        self.assertIn(sha[:7], text)


class PrePushCallsTheGuard(unittest.TestCase):
    def test_pre_push_invokes_the_cycle_line_guard(self):
        # Given the committed pre-push hook
        text = HOOK.read_text(encoding="utf-8")
        # Then it runs the cycle-line guard with a saved result and a required coach verdict
        self.assertIn("scripts/check-cycle-line.py", text)
        self.assertIn("--save", text)
        self.assertIn("--require-verdict", text)


if __name__ == "__main__":
    unittest.main()
