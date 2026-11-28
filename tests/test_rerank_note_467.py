import hashlib
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check-rerank-note.py"
RUNBOOK = ROOT / "docs" / "mob" / "STARTUP.md"

RETRO_DIR = "docs/retros"
NOTE_DIR = ".mob/records/rerank"
NO_NOTE_TAIL = "no re-rank note found under .mob/records/rerank/"

RUNBOOK_BULLET = "- Run `python scripts/check-rerank-note.py --repo .` next to `kickoff_check.py` and stop when it exits 1."
# SHA-256 of each line of docs/mob/STARTUP.md as it stood before card 467 (split on "\n"; the last
# entry is the empty string after the final newline). The card inserts one bullet after line 28
# (the first bullet of section 5) and changes no other line.
RUNBOOK_LINE_HASHES = [
    "c9b428ee1275d7994d39271261a0d629763416bc7986ff918d3b20798e5cfef6",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "20b0441313342614669d498a91ce519c4067587ca3a28b05cde4563f0ca2eb32",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "13e5513a5685d50b8f391f16af55e30b3cb0c352bbf8f2308bf4564ae5d40047",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "fa6028736b2cb9be075b85a34df1fc15eb2cff417ba2d90ff640c4e325d0dabf",
    "e5952f38ba6349b84b8735fdc0511802bdefbd6ddb756ecbbe67a06715e81d7e",
    "42cbcd216595045ed95b478766d4292fbc0d88f2ea4eb51271936dd025d1d30c",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "f99763c9e58df6d0d0885d0dc98876d1a66877414e54a83abc3c84660c890bee",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "5526acddd6406555608893a33184aee414278805e5645977b6841484791c2abc",
    "b213e99fe59933f35a4ec2808fc9b58c169e9d0215213097693e2908207725e0",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "da7c14e76030863b16b3aa48c67b6c27eb77ac3c7212150968356df1868421b1",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "c74757947cfae3e77a25338b447ed4cfe21f79546c78d9729a03a790e79cbad7",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "f191e2d7bea9fddbd3aa364a91b821fd3beb77609b8bda2a1fdaf1a5e3ba725c",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "01547e7d991b10cac339cb66b4d088b5831d81fdcff11c18b301d86ff16cd34b",
    "4e745a1535bae6093f8d32e4b0a4c1d58673eff7350fd4628ee931eab3ac575e",
    "84f95a9de702db2712fc82f74c2e92e49692d3b9a84c1ec8577cba2e9793f1bd",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "61d1fffefb4df3a934c7e976eef72dfccc6bf3d2fde0a524d93bcaef69359589",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "6a15340535e51f4867c63e3bbe048d468a9af66a995ac31f3d218cadd88820ee",
    "526b4d9508b1ca05cf0f74efbbcab246ba85f99e36d3241b03303ae58137cefd",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "f9474403f82d0358602e6aba9c13b7dae57178dd89740376f94c069d18e31056",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "f648513ddbe72ec62e7ba86342695fcf2c98e87308e697b897606bce59cc29ac",
    "3692c8a5791f5ac941d858db427a7b8ba1b69ff06cdb3c80652e0e58ecfa49d7",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "cdd45ba5545e40ceac5eb62f7de9fb811c286806ceaa8df2363cd018dc483775",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "ee512b417f0a2c55a8418eb911ba80c2d29920a7b3300ee4b451770c62efbd84",
    "0662170967d54d76a03953381a7f70a3a8f061532c27587c3dc7ff356d36ff4a",
    "337e2045ef52ff2b6cb4d90c3c5a07fb83b0b3020f7960caec8bb6270025ae14",
    "1d260437fab950a36bb3e40702f08fad108e1949d186a8a9a6dab47ec4cc7bd7",
    "63097f20d8b330664b2ca7b8f59ba0f9d4b45c9fa2f6afe9388a4d72c02821dc",
    "560710c0ec135c2d3ce51a9533f1777820934517dce1a9768ad9c3048f292bca",
    "77a29066d491a399c1c07d0eeb720189bb78fb7402b05f28a2fcbe5e1bd7fd93",
    "8ac9cb8f5b19e3c7dd4092fee42677311820abdbd66cfaba6c4dded2fc7856d4",
    "b74a02141400e4a6691b35bfedc0d056a03fc9ba3a4668058f0a98383b25fc7a",
    "f34dd1a990ec8a5597578b257e7b320ed5aa7f9ce26e59cb6c8d1f8942901049",
    "f0f7eb3cfe0a77760bfc06543e88bde4b21990e450715afaf837117aa5227209",
    "04a0d622b1ad75927831776aabf68b71a7e83799e96bf6b85328ae4dbe53e9fe",
    "d4023668bc5fcd129e2cbdd469944b588e0617e97f1a4136f35971cf90ab51fe",
    "e66aaa25936273a722314a906f08772b31752e433fecbd8dde93a7bfa1495663",
    "4bfaa5a84ecf71154ab92e2f4ce14012a11188cd64be47ebb404e8e54ffbc258",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
]
FIRST_BULLET_OF_SECTION_5_OFFSET = 2  # lines after the "## 5. The loop" heading: the blank line, then the first bullet

AUTHOR_ENV = {
    "GIT_AUTHOR_NAME": "Mob",
    "GIT_AUTHOR_EMAIL": "mob@example.com",
    "GIT_COMMITTER_NAME": "Mob",
    "GIT_COMMITTER_EMAIL": "mob@example.com",
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
}


def retro_path(name):
    return "%s/%s.md" % (RETRO_DIR, name)


def note_path(name):
    return "%s/%s.md" % (NOTE_DIR, name)


class RerankNoteCheckTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.tmp = Path(temporary.name).resolve()
        self.repo = self.tmp / "repo"
        self.repo.mkdir()
        self.clock = 0
        self.git(self.repo, "init", "-q", "-b", "main")

    # --- fixture helpers: every git call is `git -C <path>` with <path> inside the temporary directory ---

    def inside_tmp(self, path):
        resolved = Path(path).resolve()
        return resolved == self.tmp or self.tmp in resolved.parents

    def git(self, repo, *args, date=None):
        if not self.inside_tmp(repo):
            raise RuntimeError("git called outside the temporary directory: %s" % repo)
        env = dict(os.environ)
        env.update(AUTHOR_ENV)
        stamp = date or "2026-11-%02dT12:00:00Z" % (1 + self.clock)
        env["GIT_AUTHOR_DATE"] = stamp
        env["GIT_COMMITTER_DATE"] = stamp
        done = subprocess.run(
            ["git", "-C", str(repo), *args], env=env, text=True, capture_output=True, check=False
        )
        if done.returncode != 0:
            raise RuntimeError("git %s failed: %s" % (" ".join(args), done.stderr))
        return done.stdout.rstrip("\n")

    def write(self, rel, text):
        path = self.repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return path

    def commit(self, *rels, date=None):
        """Commit the given files (each written first by the caller) as one commit."""
        self.git(self.repo, "add", "--", *rels)
        self.clock += 1
        self.git(self.repo, "commit", "-q", "-m", "commit %d" % self.clock, date=date)
        return self.git(self.repo, "rev-parse", "HEAD")

    def commit_new(self, rels, body="x", date=None):
        for rel in rels:
            self.write(rel, "# %s\n\n%s\n" % (rel, body))
        return self.commit(*rels, date=date)

    def edit_and_commit(self, rel, body, date=None):
        self.write(rel, "# %s\n\n%s\n" % (rel, body))
        return self.commit(rel, date=date)

    def status(self):
        return self.git(self.repo, "status", "--porcelain=v1", "--untracked-files=all")

    def run_check(self, *extra, repo=None, env_extra=None, cwd=None, use_repo_flag=True):
        args = [sys.executable, str(SCRIPT)]
        if use_repo_flag:
            args += ["--repo", str(self.repo if repo is None else repo)]
        args += list(extra)
        env = dict(os.environ)
        env.update(AUTHOR_ENV)
        env.update(env_extra or {})
        return subprocess.run(
            args, env=env, text=True, capture_output=True, check=False, cwd=str(cwd or self.tmp)
        )

    def assert_fails_with(self, done, stderr_line):
        self.assertEqual(done.returncode, 1, "stdout=%r stderr=%r" % (done.stdout, done.stderr))
        self.assertEqual(done.stdout, "")
        self.assertEqual(done.stderr.splitlines(), [stderr_line])

    def assert_passes_with(self, done, stdout_line):
        self.assertEqual(done.returncode, 0, "stdout=%r stderr=%r" % (done.stdout, done.stderr))
        self.assertEqual(done.stdout.splitlines(), [stdout_line])
        self.assertEqual(done.stderr, "")

    # --- Criterion 1: no note, then a note in the same commit as the retro or a later one ---

    def test_no_note_exits_1_naming_the_retro(self):
        # Given a repository with a retro committed and no file under .mob/records/rerank/
        retro = retro_path("card-9001-2026-11-27")
        self.commit_new([retro])
        # When the check runs
        done = self.run_check()
        # Then it exits 1 and names the retro with the no-note line on stderr, nothing on stdout
        self.assert_fails_with(done, "%s: %s" % (retro, NO_NOTE_TAIL))

    def test_note_committed_in_a_later_commit_exits_0(self):
        # Given a retro committed, then a note committed in a later commit
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("2026-11-27-card-9001-retro")
        self.commit_new([retro])
        self.assert_fails_with(self.run_check(), "%s: %s" % (retro, NO_NOTE_TAIL))
        self.commit_new([note])
        # When the check runs again
        done = self.run_check()
        # Then it exits 0 and stdout holds the committed-in-or-after line, stderr empty
        self.assert_passes_with(done, "%s: committed in or after %s" % (note, retro))

    def test_note_committed_in_the_same_commit_as_the_retro_exits_0(self):
        # Given a retro and a note committed together in one commit
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("2026-11-27-card-9001-retro")
        self.commit_new([retro, note])
        # When the check runs
        done = self.run_check()
        # Then it exits 0 (same commit counts as "in")
        self.assert_passes_with(done, "%s: committed in or after %s" % (note, retro))

    def test_default_repo_is_the_current_directory(self):
        # Given a retro and a later note committed in a repository
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("n1")
        self.commit_new([retro])
        self.commit_new([note])
        # When the check runs with no --repo, from inside the repository
        done = self.run_check(use_repo_flag=False, cwd=self.repo)
        # Then it behaves as with --repo . and exits 0 with the same line
        self.assert_passes_with(done, "%s: committed in or after %s" % (note, retro))

    def test_paths_in_lines_are_relative_to_the_repo_root_with_forward_slashes(self):
        # Given a retro committed with no note and the check run from a different directory
        retro = retro_path("card-9001-2026-11-27")
        self.commit_new([retro])
        elsewhere = self.tmp / "elsewhere"
        elsewhere.mkdir()
        # When the check runs with an absolute --repo from that directory
        done = self.run_check(cwd=elsewhere)
        # Then the named retro is the repo-relative forward-slash path, not an absolute or backslash path
        self.assert_fails_with(done, "%s: %s" % (retro, NO_NOTE_TAIL))

    def test_the_check_does_not_change_the_repository(self):
        # Given a repository holding a committed retro, a committed note and an untracked note
        retro = retro_path("card-9001-2026-11-27")
        self.commit_new([retro])
        self.commit_new([note_path("n1")])
        self.write(note_path("n2"), "untracked\n")
        head = self.git(self.repo, "rev-parse", "HEAD")
        status_before = self.status()
        # When the check runs
        done = self.run_check()
        # Then it ran and refused the untracked note, and HEAD and the status are unchanged (the check only reads)
        self.assert_fails_with(done, "%s: not committed" % note_path("n2"))
        self.assertEqual(self.git(self.repo, "rev-parse", "HEAD"), head)
        self.assertEqual(self.status(), status_before)

    # --- Criterion 2: an older note, a note never committed ---

    def test_note_committed_before_the_retro_is_older_even_with_a_later_clock_and_file_time(self):
        # Given a note committed first (author and committer date later than the retro's, file time in the future)
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("n1")
        self.commit_new([note], date="2026-12-25T12:00:00Z")
        os.utime(self.repo / note, (4102444800, 4102444800))  # year 2100
        # and the retro committed after it, with an earlier date
        self.commit_new([retro], date="2026-11-01T12:00:00Z")
        # When the check runs
        done = self.run_check()
        # Then it exits 1 saying the note is older than the retro; clocks play no part
        self.assert_fails_with(done, "%s: older than the retro (%s)" % (note, retro))

    def test_note_with_an_earlier_clock_but_committed_after_the_retro_exits_0(self):
        # Given a retro committed with a late date and a note committed after it with an early date and an old file time
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("n1")
        self.commit_new([retro], date="2026-12-25T12:00:00Z")
        self.commit_new([note], date="2026-11-01T12:00:00Z")
        os.utime(self.repo / note, (946684800, 946684800))  # year 2000
        # When the check runs
        done = self.run_check()
        # Then history order wins: it exits 0
        self.assert_passes_with(done, "%s: committed in or after %s" % (note, retro))

    def test_untracked_note_exits_1_not_committed(self):
        # Given a retro committed and a note that exists in the working tree but is untracked
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("n1")
        self.commit_new([retro])
        self.write(note, "# untracked\n")
        # When the check runs
        done = self.run_check()
        # Then it exits 1 saying the note is not committed
        self.assert_fails_with(done, "%s: not committed" % note)

    def test_added_but_uncommitted_note_exits_1_not_committed(self):
        # Given a retro committed and a note that is staged (git add) but not committed
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("n1")
        self.commit_new([retro])
        self.write(note, "# staged\n")
        self.git(self.repo, "add", "--", note)
        self.assertTrue(self.status().startswith("A "), self.status())
        # When the check runs
        done = self.run_check()
        # Then it exits 1 saying the note is not committed
        self.assert_fails_with(done, "%s: not committed" % note)

    def test_ignored_note_with_no_commit_exits_1_not_committed(self):
        # Given a retro and a .gitignore committed, and a note the ignore file hides (status prints nothing, log is empty)
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("n1")
        self.write(".gitignore", "%s\n" % note)
        self.commit_new([retro])
        self.commit(".gitignore")
        self.write(note, "# ignored\n")
        self.assertEqual(self.status(), "")
        # When the check runs
        done = self.run_check()
        # Then it exits 1 saying the note is not committed (the empty log branch of the contract table)
        self.assert_fails_with(done, "%s: not committed" % note)

    def test_uncommitted_note_fails_even_when_a_committed_note_passes(self):
        # Given a retro, a note committed after it, and a second note never committed
        retro = retro_path("card-9001-2026-11-27")
        good = note_path("a-good")
        stray = note_path("b-stray")
        self.commit_new([retro])
        self.commit_new([good])
        self.write(stray, "# untracked\n")
        # When the check runs
        done = self.run_check()
        # Then it exits 1 naming the uncommitted note, as criterion 2 asks
        self.assert_fails_with(done, "%s: not committed" % stray)

    def test_tracked_note_with_uncommitted_edits_counts_by_its_last_commit(self):
        # Given a retro, a note committed after it, and then an uncommitted edit of that note (status shows " M")
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("n1")
        self.commit_new([retro])
        self.commit_new([note])
        self.write(note, "# edited, not committed\n")
        self.assertTrue(self.status().startswith(" M"), self.status())
        # When the check runs
        done = self.run_check()
        # Then it exits 0: the note counts by its last commit, not as "not committed"
        self.assert_passes_with(done, "%s: committed in or after %s" % (note, retro))

    def test_tracked_older_note_edited_in_the_working_tree_is_still_older(self):
        # Given a note committed before the retro and then edited (uncommitted) after it
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("n1")
        self.commit_new([note])
        self.commit_new([retro])
        self.write(note, "# edited later, not committed\n")
        # When the check runs
        done = self.run_check()
        # Then it exits 1 older than the retro (the edit does not make it newer)
        self.assert_fails_with(done, "%s: older than the retro (%s)" % (note, retro))

    def test_note_edited_and_recommitted_after_the_retro_exits_0(self):
        # Given a note first committed before the retro, then changed in a commit after the retro
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("n1")
        self.commit_new([note])
        self.commit_new([retro])
        self.edit_and_commit(note, "revised after the retro")
        # When the check runs
        done = self.run_check()
        # Then the note's newest commit is after the retro, so it exits 0
        self.assert_passes_with(done, "%s: committed in or after %s" % (note, retro))

    def test_one_older_and_one_newer_note_exits_0_naming_the_newer(self):
        # Given an older note, the retro, then a newer note
        retro = retro_path("card-9001-2026-11-27")
        older = note_path("a-older")
        newer = note_path("b-newer")
        self.commit_new([older])
        self.commit_new([retro])
        self.commit_new([newer])
        # When the check runs
        done = self.run_check()
        # Then any qualifying note passes: exit 0 naming the newer note
        self.assert_passes_with(done, "%s: committed in or after %s" % (newer, retro))

    # --- Criterion 3: the previous retro is the one whose newest commit is latest in history ---

    def test_newest_retro_by_history_is_chosen_not_by_name(self):
        # Given retro B (name sorts last) committed first and retro A (name sorts first) committed second
        retro_b = retro_path("card-9002-2026-11-28")
        retro_a = retro_path("card-9001-2026-11-27")
        self.commit_new([retro_b])
        self.commit_new([retro_a])
        # When the check runs with no note
        done = self.run_check()
        # Then the retro named is A, the later one in history
        self.assert_fails_with(done, "%s: %s" % (retro_a, NO_NOTE_TAIL))

    def test_note_between_two_retros_is_older_than_the_newer_retro(self):
        # Given retro A, then a note, then retro B
        retro_a = retro_path("card-9001-2026-11-27")
        retro_b = retro_path("card-9002-2026-11-28")
        note = note_path("n1")
        self.commit_new([retro_a])
        self.commit_new([note])
        self.commit_new([retro_b])
        # When the check runs
        done = self.run_check()
        # Then the previous retro is B and the note is older than it
        self.assert_fails_with(done, "%s: older than the retro (%s)" % (note, retro_b))

    def test_note_after_the_newest_retro_passes_with_several_retros(self):
        # Given retro A, a note, retro B, then a second note
        retro_a = retro_path("card-9001-2026-11-27")
        retro_b = retro_path("card-9002-2026-11-28")
        self.commit_new([retro_a])
        self.commit_new([note_path("n1")])
        self.commit_new([retro_b])
        newest = note_path("n2")
        self.commit_new([newest])
        # When the check runs
        done = self.run_check()
        # Then it exits 0 against retro B
        self.assert_passes_with(done, "%s: committed in or after %s" % (newest, retro_b))

    def test_a_retro_edited_in_a_later_commit_becomes_the_newest(self):
        # Given retro A, retro B, a note after both, then retro A edited and committed (its newest commit is now latest)
        retro_a = retro_path("card-9001-2026-11-27")
        retro_b = retro_path("card-9002-2026-11-28")
        note = note_path("n1")
        self.commit_new([retro_a])
        self.commit_new([retro_b])
        self.commit_new([note])
        self.edit_and_commit(retro_a, "amended after the note")
        # When the check runs
        done = self.run_check()
        # Then the previous retro is A (newest commit latest) and the note is older than it
        self.assert_fails_with(done, "%s: older than the retro (%s)" % (note, retro_a))

    def test_retros_in_one_commit_tie_and_the_first_path_in_order_is_named(self):
        # Given two retros committed in the same commit and no note
        retro_a = retro_path("card-9001-2026-11-27")
        retro_b = retro_path("card-9002-2026-11-28")
        self.commit_new([retro_b, retro_a])
        # When the check runs
        done = self.run_check()
        # Then the tie is broken by path order: the lexicographically first path is named
        self.assert_fails_with(done, "%s: %s" % (retro_a, NO_NOTE_TAIL))

    def test_tied_retros_with_a_note_in_a_later_commit_exit_0_naming_the_first_path(self):
        # Given two retros in one commit and a note in a later commit
        retro_a = retro_path("card-9001-2026-11-27")
        retro_b = retro_path("card-9002-2026-11-28")
        note = note_path("n1")
        self.commit_new([retro_a, retro_b])
        self.commit_new([note])
        # When the check runs
        done = self.run_check()
        # Then it exits 0 and the line names the tie-break retro (first path)
        self.assert_passes_with(done, "%s: committed in or after %s" % (note, retro_a))

    def test_tied_retros_with_an_older_note_name_the_first_path(self):
        # Given a note, then two retros in one commit
        retro_a = retro_path("card-9001-2026-11-27")
        retro_b = retro_path("card-9002-2026-11-28")
        note = note_path("n1")
        self.commit_new([note])
        self.commit_new([retro_b, retro_a])
        # When the check runs
        done = self.run_check()
        # Then the older-than line names the tie-break retro
        self.assert_fails_with(done, "%s: older than the retro (%s)" % (note, retro_a))

    def test_note_in_the_same_commit_as_the_newest_retro_passes_with_an_older_retro(self):
        # Given retro A, then retro B committed together with a note
        retro_a = retro_path("card-9001-2026-11-27")
        retro_b = retro_path("card-9002-2026-11-28")
        note = note_path("n1")
        self.commit_new([retro_a])
        self.commit_new([retro_b, note])
        # When the check runs
        done = self.run_check()
        # Then it exits 0 against retro B
        self.assert_passes_with(done, "%s: committed in or after %s" % (note, retro_b))

    def test_uncommitted_retro_is_not_a_candidate(self):
        # Given a committed retro with a note after it, and a newer retro that is untracked
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("n1")
        self.commit_new([retro])
        self.commit_new([note])
        self.write(retro_path("card-9002-2026-11-28"), "# untracked retro\n")
        # When the check runs
        done = self.run_check()
        # Then the untracked retro is ignored and the committed retro decides: exit 0
        self.assert_passes_with(done, "%s: committed in or after %s" % (note, retro))

    # --- No retro, not a repository, git missing ---

    def test_no_retro_at_all_exits_1(self):
        # Given a repository with a commit but no retro (a note is committed)
        self.commit_new([note_path("n1")])
        # When the check runs
        done = self.run_check()
        # Then it exits 1 with the no-retro line
        self.assert_fails_with(done, "docs/retros: no retro found")

    def test_only_an_uncommitted_retro_counts_as_no_retro(self):
        # Given a repository with a commit and a retro that was never committed
        self.commit_new([note_path("n1")])
        self.write(retro_path("card-9001-2026-11-27"), "# untracked retro\n")
        # When the check runs
        done = self.run_check()
        # Then it exits 1 with the no-retro line
        self.assert_fails_with(done, "docs/retros: no retro found")

    def test_empty_repository_exits_1_with_the_no_retro_line(self):
        # Given a git repository with no commit and no files
        # When the check runs
        done = self.run_check()
        # Then it exits 1 with the no-retro line
        self.assert_fails_with(done, "docs/retros: no retro found")

    def test_directory_that_is_not_a_git_repository_exits_1(self):
        # Given a plain directory inside the temporary folder (no .git anywhere above it)
        plain = self.tmp / "plain"
        plain.mkdir()
        # (the temporary folder itself holds no .git; the repo fixture is the sibling folder)
        # When the check runs with --repo pointing at it
        done = self.run_check(repo=plain, env_extra={"GIT_CEILING_DIRECTORIES": str(self.tmp)})
        # Then it exits 1 with the not-a-git-repository line naming the path as given
        self.assert_fails_with(done, "%s: not a git repository" % plain)

    def test_missing_git_executable_exits_1(self):
        # Given a repository and a PATH with no git on it
        retro = retro_path("card-9001-2026-11-27")
        self.commit_new([retro])
        empty_bin = self.tmp / "emptybin"
        empty_bin.mkdir()
        # When the check runs
        done = self.run_check(env_extra={"PATH": str(empty_bin)})
        # Then it exits 1 with the git-not-found line on stderr
        self.assert_fails_with(done, "git executable not found")

    # --- Boundary tests B1 to B6 (QA review of the green; declared in slice Amendment 1; they pass on arrival) ---

    def recreate_removed_note(self, retro, note):
        """Retro, then note, then the note removed in a later commit, then the note file written again (untracked)."""
        self.commit_new([retro])
        self.commit_new([note])
        self.git(self.repo, "rm", "-q", "--", note)
        self.clock += 1
        self.git(self.repo, "commit", "-q", "-m", "remove note")
        self.write(note, "# re-created\n")

    def remove_loose_tree_of(self, commit):
        """Remove the loose root tree object of a commit from the temporary repository's .git only."""
        tree = self.git(self.repo, "rev-parse", "%s^{tree}" % commit)
        obj = self.repo / ".git" / "objects" / tree[:2] / tree[2:]
        self.assertTrue(self.inside_tmp(obj))
        self.assertTrue(obj.is_file(), "expected a loose object at %s" % obj)
        os.chmod(obj, 0o700)
        obj.unlink()

    def test_b1_note_recreated_untracked_after_its_removal_is_not_committed(self):
        # B1 (catches Q17, Q19)
        # Given a retro committed, a note committed after it, the note removed in a later commit,
        #   then the note file written again and left untracked (status starts with ??)
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("n1")
        self.recreate_removed_note(retro, note)
        self.assertTrue(self.status().startswith("??"))
        # When the check runs
        done = self.run_check()
        # Then it exits 1, stdout is empty and stderr is exactly the not-committed line
        self.assert_fails_with(done, "%s: not committed" % note)

    def test_b2_note_recreated_and_added_after_its_removal_is_not_committed(self):
        # B2 (catches Q18, Q19)
        # Given the B1 history, then git add of the re-created note (status starts with "A ")
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("n1")
        self.recreate_removed_note(retro, note)
        self.git(self.repo, "add", "--", note)
        self.assertTrue(self.status().startswith("A "))
        # When the check runs
        done = self.run_check()
        # Then it exits 1 with exactly the not-committed line on stderr
        self.assert_fails_with(done, "%s: not committed" % note)

    def test_b3_failing_status_stops_the_check(self):
        # B3 (catches Q15, Q16)
        # Given a retro committed and a note committed after it, then the temporary repository's
        #   .git/index overwritten with garbage bytes
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("n1")
        self.commit_new([retro])
        self.commit_new([note])
        index = self.repo / ".git" / "index"
        self.assertTrue(self.inside_tmp(index))
        index.write_bytes(b"this is not a git index\x00\xff\xfe" * 8)
        # When the check runs
        done = self.run_check()
        # Then it exits 1, stdout is empty and stderr is exactly the cannot-check-status line
        self.assert_fails_with(done, "%s: cannot check status" % note)

    def test_b4_failing_log_for_a_retro_stops_the_check(self):
        # B4 (catches Q06, Q07)
        # Given a retro in C1, an unrelated file in C2 and a note in C3, then the loose root tree
        #   object of C1 removed from the temporary repository's .git/objects
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("n1")
        c1 = self.commit_new([retro])
        self.commit_new(["unrelated.txt"])
        self.commit_new([note])
        self.remove_loose_tree_of(c1)
        # When the check runs
        done = self.run_check()
        # Then it exits 1 with exactly the retro's cannot-read-commit-log line on stderr
        self.assert_fails_with(done, "%s: cannot read commit log" % retro)

    def test_b5_failing_log_for_a_note_stops_the_check(self):
        # B5 (catches Q06, Q07)
        # Given a note in C1, an unrelated file in C2 and a retro in C3, then the loose root tree
        #   object of C1 removed
        retro = retro_path("card-9001-2026-11-27")
        note = note_path("n1")
        c1 = self.commit_new([note])
        self.commit_new(["unrelated.txt"])
        self.commit_new([retro])
        self.remove_loose_tree_of(c1)
        # When the check runs
        done = self.run_check()
        # Then it exits 1 with exactly the note's cannot-read-commit-log line on stderr
        self.assert_fails_with(done, "%s: cannot read commit log" % note)

    def test_b6_previous_retro_is_chosen_by_history_not_by_commit_clock(self):
        # B6 (catches Q47)
        # Given retro card-1-a committed with author and committer date 2026-11-20, a note committed
        #   next with 2026-11-21, then retro card-2-b committed last with 2026-11-02
        retro_a = retro_path("card-1-a")
        retro_b = retro_path("card-2-b")
        note = note_path("n1")
        self.commit_new([retro_a], date="2026-11-20T12:00:00Z")
        self.commit_new([note], date="2026-11-21T12:00:00Z")
        self.commit_new([retro_b], date="2026-11-02T12:00:00Z")
        # When the check runs
        done = self.run_check()
        # Then it exits 1 with exactly the older-than-the-retro line naming card-2-b on stderr
        self.assert_fails_with(done, "%s: older than the retro (%s)" % (note, retro_b))


class RunbookGuardTests(unittest.TestCase):
    def runbook_lines(self):
        return RUNBOOK.read_text(encoding="utf-8").split("\n")

    def test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet(self):
        # Given docs/mob/STARTUP.md
        lines = self.runbook_lines()
        heading = lines.index("## 5. The loop")
        # When section 5 is read
        # Then the first bullet sits FIRST_BULLET_OF_SECTION_5_OFFSET lines below the heading (so lines added or
        # removed above section 5 do not matter) and is followed directly by the exact check bullet, which
        # appears once in the file
        first_bullet = next(i for i in range(heading, len(lines)) if lines[i].startswith("- "))
        self.assertEqual(first_bullet - heading, FIRST_BULLET_OF_SECTION_5_OFFSET)
        self.assertEqual(lines[first_bullet + 1], RUNBOOK_BULLET)
        self.assertEqual(lines.count(RUNBOOK_BULLET), 1)

    def test_every_other_line_of_runbook_section_5_is_unchanged(self):
        # Given docs/mob/STARTUP.md (section 5 runs from its "## 5." heading up to the "## 6." heading)
        # and the pinned hashes of the lines of section 5 as they stood before card 467
        def sha(line):
            return hashlib.sha256(line.encode("utf-8")).hexdigest()

        lines = self.runbook_lines()
        start = lines.index("## 5. The loop")
        end = lines.index("## 6. Escalation")
        section = lines[start:end]
        pinned = RUNBOOK_LINE_HASHES[
            RUNBOOK_LINE_HASHES.index(sha("## 5. The loop")):RUNBOOK_LINE_HASHES.index(sha("## 6. Escalation"))
        ]
        # When the new bullet is taken out of section 5
        # Then the remaining lines of section 5 are exactly the pinned ones, in order (nothing else
        # added, removed or edited there); lines outside section 5 are not pinned
        without_bullet = [line for line in section if line != RUNBOOK_BULLET]
        self.assertEqual([sha(line) for line in without_bullet], pinned)
        # and the bullet itself is present in section 5 (so this test fails until the sentence is added)
        self.assertEqual(len(section), len(pinned) + 1)


if __name__ == "__main__":
    unittest.main()
