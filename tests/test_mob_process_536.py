"""Card 536 red: the pre-push process check reads every card record's first commit in one git pass.

Criteria (board/536-*.md, .mob/records/536/slice.md):
  1. On the repository's history the check gives the same output and exit code as today's (the baseline in
     mob_process_536_baseline.txt), finishes in under 30 s, and reads the records' first commits with a fixed
     number of git log calls that does not grow with the number of records.
  2. A record added and later renamed keeps the first commit and date `git log --diff-filter=A --follow` gives.
  3. A staged-but-uncommitted record and a shallow clone are reported as today's check reports them, with the
     same exit code and no traceback.

Characterisation tests (declared in the slice; they pass on today's code and pin what the green must keep):
  test_worktree_check_output_and_exit_code_equal_the_baseline, test_renamed_record_keeps_first_commit_and_date,
  test_staged_only_record_is_reported_as_unreadable_input, test_shallow_clone_is_reported_as_today,
  test_failing_batch_log_call_gives_exit_one_and_no_traceback, test_failing_follow_walk_for_a_renamed_record,
  test_unexpected_os_error_from_git_is_reported_as_unreadable_input.
Failing on today's code for the predicted reason (two `git log --follow` calls per record, so time and call count grow
with the records): test_worktree_check_finishes_in_under_30_seconds,
test_log_call_count_does_not_grow_with_the_number_of_records, test_one_renamed_record_adds_one_log_call_not_one_per_record,
test_worktree_log_calls_stay_at_a_fixed_number.

Every git call except the one worktree characterisation runs inside a tempfile.TemporaryDirectory.
"""
import contextlib, importlib.util, io, json, os, subprocess, tempfile, time, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORKTREE = HERE.parent
BASELINE = HERE / "mob_process_536_baseline.txt"
SPEC = importlib.util.spec_from_file_location("mob_process", WORKTREE / "scripts/mob_process.py")
mob = importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(mob)

ROLES = ("ready", "slice", "red", "green", "ship", "signoff")
BASE_DATE = "2026-01-01T00:00:00Z"


def issue(card, closed="2099-01-01T00:00:00Z"):
    return {"number": card + 1000, "title": f"({card}) work", "labels": ["card"], "closedAt": closed, "events": []}


def record_text(card, red_evidence="D1"):
    seats = [{"role": role, "seat": "Claude" if role == "signoff" else "Codex", "model": "test",
              "evidence": red_evidence if role == "red" else f"D{card}{i}"} for i, role in enumerate(ROLES)]
    return json.dumps({"schema": 1, "card": card, "title": "work", "process": "mob", "seats": seats,
                       "retro": "docs/retros/r.md", "notes": ""})


class Repo:
    """A temporary repository with the files check_records reads, and deterministic commit dates."""

    def __init__(self, path):
        self.root = Path(path)
        for name in (".mob/records", "docs/decisions", "docs/retros"):
            (self.root / name).mkdir(parents=True, exist_ok=True)
        (self.root / ".mob/records/LEGACY.json").write_text(json.dumps({"cards": []}), encoding="utf-8")
        (self.root / "DRIVERS.md").write_text("| Driver | Status |\n|---|---|\n| Codex | available |\n| Claude | available |", encoding="utf-8")
        (self.root / "docs/decisions/note.md").write_text("no anchors\n", encoding="utf-8")
        (self.root / "docs/retros/r.md").write_text("Cards: 1\n", encoding="utf-8")
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "mob@example.com"); self.git("config", "user.name", "Mob")
        self.git("config", "core.autocrlf", "false")
        self.commit("base", BASE_DATE)

    def git(self, *args, date=None, cwd=None):
        env = dict(os.environ)
        if date:
            env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
        return subprocess.run(["git", *args], cwd=cwd or self.root, env=env, check=True, capture_output=True,
                              text=True, encoding="utf-8").stdout.strip()

    def commit(self, message, date):
        self.git("add", "-A"); self.git("commit", "-q", "-m", message, date=date)
        return self.git("rev-parse", "HEAD")

    def add_record(self, card, date, name=None, red_evidence="D1"):
        (self.root / f".mob/records/{name or f'{card:03}'}.json").write_text(record_text(card, red_evidence), encoding="utf-8")
        return self.commit(f"Card {card}: add record", date)

    def real_git(self, root=None):
        return lambda *args: mob.git_command(root or self.root, *args)


class CountingGit:
    """The git callable run_check and check_records accept, counting every `git log` call (and able to fail them)."""

    def __init__(self, real, fail_when=None, error=None):
        self.real, self.fail_when, self.error, self.logs = real, fail_when, error, []

    def __call__(self, *args):
        if args and args[0] == "log":
            self.logs.append(args)
            if self.fail_when and self.fail_when(args):
                raise self.error
        return self.real(*args)


def run_check_captured(root, issues, git):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = mob.run_check(root, issues, git=git)
    return code, out.getvalue()


def count_log_calls(plain, renamed=0):
    """Log calls check_records makes on a repository with `plain` ordinary records and `renamed` renamed ones."""
    with tempfile.TemporaryDirectory() as td:
        repo = Repo(td)
        card = 100
        for _ in range(plain):
            card += 1
            repo.add_record(card, f"2026-01-{card - 99:02}T00:00:00Z")
        for _ in range(renamed):
            card += 1
            repo.add_record(card, "2026-02-01T00:00:00Z", name=f"draft-{card}")
            repo.git("mv", f".mob/records/draft-{card}.json", f".mob/records/{card:03}.json")
            repo.commit(f"Card {card}: rename", "2026-03-01T00:00:00Z")
        git = CountingGit(repo.real_git())
        mob.check_records(repo.root, [], git)
        return len(git.logs)


_WORKTREE_RUN = {}


def worktree_run():
    """Run today's check once, read-only, on this worktree's own history (the one non-temporary git use).

    Issues are built from the records themselves (every record's card closed in 2099), so no gh or network call is
    needed and the run is deterministic."""
    if not _WORKTREE_RUN:
        issues = [issue(card) for card in sorted(mob.load_records(WORKTREE))]
        git = CountingGit(lambda *args: mob.git_command(WORKTREE, *args))
        started = time.monotonic()
        code, output = run_check_captured(WORKTREE, issues, git)
        _WORKTREE_RUN.update(code=code, output=output, seconds=time.monotonic() - started, logs=len(git.logs),
                             records=len(issues))
    return _WORKTREE_RUN


class WorktreeCharacterisationTests(unittest.TestCase):
    def test_worktree_check_output_and_exit_code_equal_the_baseline(self):
        # Given the output and exit code today's check gave on this worktree's history are committed in the baseline file
        # When the check runs on the worktree (issues built from the records, no network)
        run = worktree_run()
        # Then its output and exit code equal the baseline byte for byte (characterisation: passes today, the green keeps it)
        first, _, expected_output = BASELINE.read_text(encoding="utf-8").replace("\r\n", "\n").partition("\n")
        self.assertEqual(first, f"exit code: {run['code']}")
        self.assertEqual(expected_output, run["output"])

    def test_worktree_check_finishes_in_under_30_seconds(self):
        # Given the worktree's history with one record per closed card
        # When the check runs on it
        run = worktree_run()
        # Then it finishes in under 30 s (red: today two --follow walks per record take many minutes)
        self.assertLess(run["seconds"], 30, f"the check took {run['seconds']:.0f} s for {run['records']} records")

    def test_worktree_log_calls_stay_at_a_fixed_number(self):
        # Given the worktree's history with its many records
        # When the check runs on it through a counting git callable
        run = worktree_run()
        # Then the git log calls are one batch pass plus at most one --follow walk per renamed record, far below the
        # two per record of today (red: today it is twice the number of records)
        self.assertLess(run["logs"], run["records"], f"{run['logs']} git log calls for {run['records']} records")
        self.assertLessEqual(run["logs"], 2)


class CallCountTests(unittest.TestCase):
    def test_log_call_count_does_not_grow_with_the_number_of_records(self):
        # Given two temporary repositories with 2 and 8 plain records
        few, many = count_log_calls(2), count_log_calls(8)
        # When check_records read each record's first commit through the counting git callable
        # Then the number of git log calls is the same and is the single batch pass (red: today 4 against 16)
        self.assertEqual(few, many)
        self.assertLessEqual(many, 2)

    def test_one_renamed_record_adds_one_log_call_not_one_per_record(self):
        # Given two repositories with one renamed record, one with 3 plain records and one with 9
        small, large = count_log_calls(3, renamed=1), count_log_calls(9, renamed=1)
        # When check_records read the first commits
        # Then the count is equal in both and at most one batch pass plus one --follow walk (red: today 8 against 20)
        self.assertEqual(small, large)
        self.assertLessEqual(large, 2)


class RenameTests(unittest.TestCase):
    def build(self, td):
        repo = Repo(td)
        # Card 201 is first added under a draft name, then renamed into place; its red evidence is HEAD~1, the adding commit.
        self.first = repo.add_record(201, "2026-01-02T00:00:00Z", name="draft-201", red_evidence="HEAD~1")
        repo.git("mv", ".mob/records/draft-201.json", ".mob/records/201.json")
        repo.commit("Card 201: rename the record", "2026-03-01T00:00:00Z")
        return repo

    def test_renamed_record_keeps_first_commit_and_date(self):
        # Given card 201's record added in a commit dated 2026-01-02 under a draft name and renamed on 2026-03-01
        with tempfile.TemporaryDirectory() as td:
            repo = self.build(td)
            oracle = repo.git("log", "--diff-filter=A", "--follow", "--format=%H%x09%cI", "--", ".mob/records/201.json").splitlines()[-1]
            sha, date = oracle.split("\t")
            self.assertEqual(self.first, sha)
            # When the check reads the record's first commit and date, with the issue closed after the rename
            errors = mob.check_records(repo.root, [issue(201, "2026-04-01T00:00:00Z")], repo.real_git())
            # Then the first commit is the adding commit (the evidence HEAD~1 is "the record's own commit") and the date is not the rename's
            self.assertIn("Card 201 evidence HEAD~1 is the record's own commit", errors)
            self.assertNotIn("Card 201 record has no first-commit date", errors)
            self.assertNotIn("Card 201 record was first committed after issue closure", errors)
            # And when the issue closed between the adding commit and the rename the record's date is the adding commit's
            errors = mob.check_records(repo.root, [issue(201, "2026-02-01T00:00:00Z")], repo.real_git())
            self.assertNotIn("Card 201 record was first committed after issue closure", errors)
            # And when it closed before the adding commit the same date makes it first committed after closure
            errors = mob.check_records(repo.root, [issue(201, "2026-01-01T12:00:00Z")], repo.real_git())
            self.assertIn("Card 201 record was first committed after issue closure", errors)
            self.assertEqual("2026-01-02", date[:10])

    def test_failing_follow_walk_for_a_renamed_record(self):
        # Given the renamed record of card 201 and a git whose --follow walks fail
        with tempfile.TemporaryDirectory() as td:
            repo = self.build(td)
            git = CountingGit(repo.real_git(), lambda args: "--follow" in args, RuntimeError("follow failed"))
            # When the check reads the first commit
            code, output = run_check_captured(repo.root, [issue(201, "2026-04-01T00:00:00Z")], git)
            # Then, as today (the fallback's non-zero exit row), the missing date is reported as the unreadable input KeyError(201):
            # exit 1, no traceback, and the record's own-commit finding is not produced
            self.assertEqual(1, code)
            self.assertNotIn("Traceback", output)
            self.assertIn("::error::mob-process: check could not read its input: KeyError(201)", output.splitlines())
            self.assertNotIn("Card 201 evidence HEAD~1 is the record's own commit", output)


class UncommittedAndShallowTests(unittest.TestCase):
    def test_staged_only_record_is_reported_as_unreadable_input(self):
        # Given card 201 committed, and card 202's record staged with git add but not committed, both closed in 2026-02
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.add_record(201, "2026-01-02T00:00:00Z")
            (repo.root / ".mob/records/202.json").write_text(record_text(202), encoding="utf-8")
            repo.git("add", ".mob/records/202.json")
            issues = [issue(201, "2026-02-01T00:00:00Z"), issue(202, "2026-02-01T00:00:00Z")]
            # When the check runs
            code, output = run_check_captured(repo.root, issues, repo.real_git())
            # Then it exits 1 without a traceback and, as today, reports the staged record through the unreadable-input handler:
            # record_dates[202] is a KeyError that check_records does not catch (the design's "no first-commit date" is not what today prints)
            self.assertEqual(1, code)
            self.assertNotIn("Traceback", output)
            self.assertTrue(all(line.startswith("::error::mob-process: ") for line in output.splitlines()))
            self.assertIn("::error::mob-process: check could not read its input: KeyError(202)", output.splitlines())
            self.assertNotIn("KeyError(201)", output)
            self.assertNotIn("Card 202 record has no first-commit date", output)
        # And when no record was ever committed (the batch pass has empty output) the staged record is reported the same way
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            (repo.root / ".mob/records/202.json").write_text(record_text(202), encoding="utf-8")
            repo.git("add", ".mob/records/202.json")
            code, output = run_check_captured(repo.root, [issue(202, "2026-02-01T00:00:00Z")], repo.real_git())
            self.assertEqual(1, code)
            self.assertNotIn("Traceback", output)
            self.assertIn("::error::mob-process: check could not read its input: KeyError(202)", output.splitlines())

    def test_shallow_clone_is_reported_as_today(self):
        # Given card 201 added on 2026-01-02, a later commit on 2026-03-01, and a depth-1 clone whose history starts at the later commit
        with tempfile.TemporaryDirectory() as td:
            source = Repo(Path(td) / "source")
            source.add_record(201, "2026-01-02T00:00:00Z")
            (source.root / "later.txt").write_text("later\n", encoding="utf-8")
            source.commit("later", "2026-03-01T00:00:00Z")
            shallow = Path(td) / "shallow"
            source.git("clone", "-q", "--depth", "1", source.root.as_uri(), str(shallow), cwd=td)
            self.assertEqual("true", source.git("rev-parse", "--is-shallow-repository", cwd=shallow))
            # When the check runs in the clone, with the issue closed on 2026-02-01 (between the two commits)
            code, output = run_check_captured(shallow, [issue(201, "2026-02-01T00:00:00Z")],
                                              lambda *args: mob.git_command(shallow, *args))
            # Then it exits 1 without a traceback; the graft commit is the record's first commit (git shows every file added there), so
            # as today the record is "first committed after issue closure" and is not reported as having no date
            self.assertEqual(1, code)
            self.assertNotIn("Traceback", output)
            lines = output.splitlines()
            self.assertIn("::error::mob-process: Card 201 record was first committed after issue closure", lines)
            self.assertFalse([line for line in lines if "KeyError" in line or "no first-commit date" in line])


class GitFailureTests(unittest.TestCase):
    def test_failing_batch_log_call_gives_exit_one_and_no_traceback(self):
        # Given a committed closed record and a git callable whose every log call fails (RuntimeError, then CalledProcessError)
        for error in (RuntimeError("log failed"), subprocess.CalledProcessError(128, ["git", "log"])):
            with self.subTest(error=type(error).__name__), tempfile.TemporaryDirectory() as td:
                repo = Repo(td)
                repo.add_record(201, "2026-01-02T00:00:00Z")
                git = CountingGit(repo.real_git(), lambda args: True, error)
                # When the check runs
                code, output = run_check_captured(repo.root, [issue(201, "2026-02-01T00:00:00Z")], git)
                # Then it exits 1 with no traceback and, as today, the card with no date is reported as the unreadable input KeyError(201)
                self.assertEqual(1, code)
                self.assertNotIn("Traceback", output)
                self.assertTrue(all(line.startswith("::error::mob-process: ") for line in output.splitlines()))
                self.assertIn("::error::mob-process: check could not read its input: KeyError(201)", output.splitlines())

    def test_unexpected_os_error_from_git_is_reported_as_unreadable_input(self):
        # Given a git callable that raises an OSError (the "anything else" row) on a log call
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.add_record(201, "2026-01-02T00:00:00Z")
            git = CountingGit(repo.real_git(), lambda args: True, OSError("disk gone"))
            # When the check runs
            code, output = run_check_captured(repo.root, [issue(201, "2026-02-01T00:00:00Z")], git)
            # Then it exits 1 with the "could not read its input" annotation and no traceback, as today
            self.assertEqual(1, code)
            self.assertNotIn("Traceback", output)
            self.assertIn("check could not read its input", output)


if __name__ == "__main__":
    unittest.main()
