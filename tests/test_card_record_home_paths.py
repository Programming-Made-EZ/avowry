"""AC-342: tracked and untracked card records hold no home path of a local account.

Classes:
  RecordScanRefusesAHomePath   untracked and tracked .mob/records files
  CaptureScrubRewrites         home_paths.scrub_capture at the write boundary
  PrePushCallsTheScanner       .githooks/pre-push invokes the scanner

A failure message names a file, a line and a form id, never the matched text.
Every planted sample is built from parts at run time. Temporary repositories
are made with tempfile.mkdtemp and left in place (no test deletes anything).

Run: python -m unittest tests.test_card_record_home_paths
"""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import home_paths  # noqa: E402

SCRIPT = ROOT / "scripts" / "check-card-record-home-paths.py"
HOOK = ROOT / ".githooks" / "pre-push"
NEUTRAL = home_paths.PLACEHOLDER

BS = "\\"
ACCT = "qa" + "acct" + "7"
DRIVE = "C" + ":"
USERS = "Us" + "ers"

AUTHOR_ENV = {
    "GIT_AUTHOR_NAME": "Mob",
    "GIT_AUTHOR_EMAIL": "mob@example.com",
    "GIT_COMMITTER_NAME": "Mob",
    "GIT_COMMITTER_EMAIL": "mob@example.com",
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
}


def win(sep, account=ACCT, drive=DRIVE, users=USERS):
    return drive + sep + users + sep + account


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


def run_scan(root):
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--repo", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )


def planted_capture(account=ACCT):
    return (
        "stderr\n"
        "cwd " + win(BS, account) + BS + "projects" + BS + "phrase-lang\n"
        "end\n"
    )


class RecordScanRefusesAHomePath(unittest.TestCase):
    def test_untracked_record_with_home_path_exits_1(self):
        # Given a repository with an untracked card-record capture holding a planted home path
        root = temp_repo("ac342-untracked-")
        rel = ".mob/records/556/trial/FIX-3/observer2.err"
        path = root / Path(*rel.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(planted_capture(), encoding="utf-8", newline="\n")
        git(root, "commit", "-q", "--allow-empty", "-m", "empty")
        # When the scanner runs over tracked and untracked card records
        done = run_scan(root)
        output = done.stdout + done.stderr
        # Then it exits 1, names path:line:form, and never prints the planted account
        self.assertEqual(1, done.returncode, "stdout=%r stderr=%r" % (done.stdout, done.stderr))
        self.assertIn(rel + ":2:F1", output)
        self.assertNotIn(ACCT, output)

    def test_scrubbed_untracked_record_exits_0(self):
        # Given the same capture after the write-boundary scrub
        root = temp_repo("ac342-scrubbed-")
        rel = ".mob/records/556/trial/FIX-3/observer2.err"
        path = root / Path(*rel.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        raw = planted_capture().encode("utf-8")
        path.write_bytes(home_paths.scrub_capture(raw, accounts=(ACCT,)))
        git(root, "commit", "-q", "--allow-empty", "-m", "empty")
        # When the scanner runs
        done = run_scan(root)
        output = done.stdout + done.stderr
        # Then it exits 0 with a zero-hit count and never prints the planted account
        self.assertEqual(0, done.returncode, "stdout=%r stderr=%r" % (done.stdout, done.stderr))
        self.assertIn("0 hits in 0 files", output)
        self.assertNotIn(ACCT, output)

    def test_tracked_record_with_home_path_exits_1(self):
        # Given a tracked card record holding a planted home path
        root = temp_repo("ac342-tracked-")
        rel = ".mob/records/556/trial/RED-1/commit.out"
        path = root / Path(*rel.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("ok " + win("/") + "/projects\n", encoding="utf-8", newline="\n")
        git(root, "add", "--", rel)
        git(root, "commit", "-q", "-m", "tracked capture")
        # When the scanner runs
        done = run_scan(root)
        output = done.stdout + done.stderr
        # Then it exits 1 naming the tracked file
        self.assertEqual(1, done.returncode, "stdout=%r stderr=%r" % (done.stdout, done.stderr))
        self.assertIn(rel + ":1:F2", output)
        self.assertNotIn(ACCT, output)

    def test_gitignored_untracked_file_is_not_scanned(self):
        # Given an untracked capture that gitignore excludes
        root = temp_repo("ac342-ignored-")
        (root / ".gitignore").write_text("*.tmp\n", encoding="utf-8", newline="\n")
        git(root, "add", "--", ".gitignore")
        git(root, "commit", "-q", "-m", "ignore")
        rel = ".mob/records/556/scratch.tmp"
        path = root / Path(*rel.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(planted_capture(), encoding="utf-8", newline="\n")
        # When the scanner runs
        done = run_scan(root)
        # Then the ignored file is not a hit
        self.assertEqual(0, done.returncode, "stdout=%r stderr=%r" % (done.stdout, done.stderr))
        self.assertIn("0 hits in 0 files", done.stdout + done.stderr)


class CaptureScrubRewrites(unittest.TestCase):
    def test_scrub_capture_rewrites_home_path_and_standalone_account(self):
        # Given CLI capture bytes holding a planted home path and the planted account as a whole word
        payload = (
            "log\nsee " + win(BS) + BS + "projects\nran as " + ACCT + "\n"
        ).encode("utf-8")
        # When the write-boundary scrub runs
        got = home_paths.scrub_capture(payload, accounts=(ACCT,))
        # Then the account segment and the standalone name become the placeholder
        self.assertNotIn(ACCT.encode("utf-8"), got)
        self.assertIn(NEUTRAL.encode("ascii"), got)
        self.assertEqual(0, len(home_paths.find("capture.err", got.decode("utf-8"), (ACCT,))))


class PrePushCallsTheScanner(unittest.TestCase):
    def test_pre_push_invokes_the_card_record_scanner(self):
        # Given the committed pre-push hook
        text = HOOK.read_text(encoding="utf-8")
        # Then it runs the card-record scanner before the push proceeds
        self.assertIn("scripts/check-card-record-home-paths.py", text)


if __name__ == "__main__":
    unittest.main()
