"""Card 536 red: the pre-push process check reads every card record's first commit in one git pass.

Criteria (board/536-*.md, .mob/records/536/slice.md):
  1. On the repository's history the check gives the same output and exit code as today's (main's check, run live on
     the same checkout; Note 4 replaced the frozen baseline file), finishes in under 30 s, and reads the records' first commits with a fixed
     number of git log calls that does not grow with the number of records.
  2. A record added and later renamed keeps the first commit and date `git log --diff-filter=A --follow` gives.
  3. A staged-but-uncommitted record and a shallow clone are reported as today's check reports them, with the
     same exit code and no traceback.

Characterisation tests (declared in the slice; they pass on today's code and pin what the green must keep):
  test_worktree_check_output_and_exit_code_equal_main_checks_run_live (slice Note 4: it replaced the comparison with the
  baseline frozen at the red), test_renamed_record_keeps_first_commit_and_date,
  test_staged_only_record_is_reported_as_unreadable_input, test_shallow_clone_is_reported_as_today,
  test_failing_batch_log_call_gives_exit_one_and_no_traceback, test_failing_follow_walk_for_a_renamed_record,
  test_unexpected_os_error_from_git_is_reported_as_unreadable_input.
Failing on today's code for the predicted reason (two `git log --follow` calls per record, so time and call count grow
with the records): test_worktree_check_finishes_in_under_30_seconds,
test_log_call_count_does_not_grow_with_the_number_of_records, test_one_renamed_record_adds_one_log_call_not_one_per_record,
test_worktree_log_calls_stay_at_a_fixed_number.

Every git call except the one worktree characterisation runs inside a tempfile.TemporaryDirectory.
"""
import collections, contextlib, hashlib, importlib.util, io, json, os, subprocess, tempfile, time, unittest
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


def record_text(card, red_evidence="D1", evidence=None):
    """A valid card record; `evidence` maps a role to the evidence value that replaces its default D<card><index> anchor."""
    evidence = evidence or {}
    seats = [{"role": role, "seat": "Claude" if role == "signoff" else "Codex", "model": "test",
              "evidence": evidence.get(role, red_evidence if role == "red" else f"D{card}{i}")} for i, role in enumerate(ROLES)]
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

    def add_record(self, card, date, name=None, red_evidence="D1", evidence=None):
        (self.root / f".mob/records/{name or f'{card:03}'}.json").write_text(record_text(card, red_evidence, evidence), encoding="utf-8")
        return self.commit(f"Card {card}: add record", date)

    def real_git(self, root=None):
        return lambda *args, **kwargs: mob.git_command(root or self.root, *args, **kwargs)

    def anchors(self, *cards):
        """Commit the decision anchors D<card>0..D<card>5 (each mentions its card), so a record's default evidence passes."""
        text = "".join(f'<a id="d{card}{i}"></a> Card {card} decision\n' for card in cards for i in range(len(ROLES)))
        (self.root / "docs/decisions/anchors.md").write_text(text, encoding="utf-8")
        return self.commit("decision anchors", BASE_DATE)

    def evidence_commit(self, card, date, message=None, name=None):
        """A commit that cites `Card <card>` (unless `message` says otherwise) and can serve as seat evidence."""
        self.evidence_count = getattr(self, "evidence_count", 0) + 1
        name = name or f"{card}-{self.evidence_count}"
        (self.root / "evidence").mkdir(exist_ok=True)
        (self.root / "evidence" / f"{name}.txt").write_text(f"{name}\n", encoding="utf-8")
        return self.commit(f"Card {card}: evidence {name}" if message is None else message, date)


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
    def test_worktree_check_output_and_exit_code_equal_main_checks_run_live(self):
        # Given (slice Note 4) main's scripts/mob_process.py, read from the branch main and written to a temporary folder,
        # and this worktree's own check, both to run on this same checkout at the same moment with the same issues
        # (built from the records, no network) and the same kind of git callable
        with tempfile.TemporaryDirectory() as td:
            source = subprocess.run(["git", "show", "main:scripts/mob_process.py"], cwd=WORKTREE, check=True,
                                    capture_output=True).stdout
            (Path(td) / "mob_process_main.py").write_bytes(source)
            spec = importlib.util.spec_from_file_location("mob_process_main", Path(td) / "mob_process_main.py")
            main_mob = importlib.util.module_from_spec(spec); spec.loader.exec_module(main_mob)
            issues = [issue(card) for card in sorted(mob.load_records(WORKTREE))]
            # When main's check runs, then immediately the worktree's check (a fresh run, not the cached one)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                main_code = main_mob.run_check(WORKTREE, issues, git=lambda *args: main_mob.git_command(WORKTREE, *args))
            main_lines = out.getvalue().splitlines()
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = mob.run_check(WORKTREE, issues, git=lambda *args: mob.git_command(WORKTREE, *args))
            lines = out.getvalue().splitlines()
        # Then the output lines and the exit codes are identical (characterisation: the new check keeps what main's prints,
        # whatever the branch's own commits do to lines such as the MOB.md staleness one)
        self.assertEqual(main_code, code)
        self.assertEqual(main_lines, lines)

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


# ---------------------------------------------------------------------------------------------------------------------
# Second red (ctx-536r2, D320): the evidence reads inside check_records.
#
# Amendment 1 and the architect addendum replace the per-seat `merge-base`, `show` and `rev-parse` calls with one
# `git cat-file --batch` for every evidence value plus the existing `rev-list` ancestry map.  Contract table (addendum
# section 2) -> test:
#   ancestry map, exit 0, non-empty ........ every fixture below; EvidenceCallCountTests
#   ancestry map, failure .................. EvidenceGitFailureTests.test_failing_ancestry_map_is_reported_as_unreadable_input
#   batch, commit entry .................... test_valid_evidence_*, the date tests, the message tests, the reuse test
#   batch, `<value> missing` ............... test_missing_object_or_ref_is_not_a_reachable_matching_commit
#   batch, non-commit type (blob, tree) .... test_blob_or_tree_cited_as_evidence_is_not_a_reachable_matching_commit
#   batch, ambiguous short sha ............. test_ambiguous_short_sha_is_not_a_reachable_matching_commit
#   batch, empty (only decision evidence) .. test_only_decision_evidence_makes_no_evidence_reads
#   batch, exit != 0 / anything else ....... EvidenceGitFailureTests.test_failing_evidence_batch_is_contained
# plus the Correction 1 hostile-input fixtures: the unknown file, the repeated record, the reordered records.
# Fixture tests pin today's exact output line and exit code (they pass on main's check_records); the call-count test
# is the one that fails, because today's check_records still calls merge-base, show and rev-parse per evidence value.
# ---------------------------------------------------------------------------------------------------------------------
MISSING_SHA = "0123456789abcdef0123456789abcdef01234567"


class CallCounter:
    """The git callable run_check and check_records accept, counting every call by its git subcommand.

    `fail` maps a subcommand to the exception raised instead of running it; keyword arguments (a future stdin) pass through."""

    def __init__(self, real, fail=None):
        self.real, self.fail, self.counts = real, fail or {}, collections.Counter()

    def __call__(self, *args, **kwargs):
        name = args[0] if args else ""
        self.counts[name] += 1
        if name in self.fail:
            raise self.fail[name]
        return self.real(*args, **kwargs)


def card_lines(output, card):
    """The check's own annotation lines about one card, except the retro lines the fixtures do not care about."""
    prefix = f"::error::mob-process: Card {card:03} "
    return [line for line in output.splitlines() if line.startswith(prefix) and " retro " not in line]


def evidence_error(card, value, text):
    return f"::error::mob-process: Card {card:03} evidence {value} {text}"


def unreachable(card, value):
    return evidence_error(card, value, "is not a reachable matching commit")


def blob_with_prefix(prefix):
    """Bytes whose git blob sha starts with `prefix`, found by hashing (about 16**len(prefix) tries)."""
    for i in range(10_000_000):
        data = f"collide {i}\n".encode()
        if hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest().startswith(prefix):
            return data
    raise AssertionError(f"no blob found for the prefix {prefix}")


class EvidenceCallCountTests(unittest.TestCase):
    def counted(self, records):
        """Counts of every git subcommand check_records runs on a repository whose `records` cards each cite three commits."""
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            cards = [201 + k for k in range(records)]
            repo.anchors(*cards)
            for k, card in enumerate(cards, start=1):
                shas = {role: repo.evidence_commit(card, f"2026-02-{k:02}T0{n}:00:00Z") for n, role in enumerate(("red", "green", "ship"), start=1)}
                repo.add_record(card, f"2026-02-{k:02}T12:00:00Z", red_evidence=shas["red"], evidence=shas)
            git = CallCounter(repo.real_git())
            errors = mob.check_records(repo.root, [], git)
            self.assertEqual([], [e for e in errors if "evidence" in e], "the fixture's evidence is all valid")
            return git.counts

    def test_evidence_reads_are_one_cat_file_and_no_merge_base_rev_parse_or_show(self):
        # Given a repository with 2 records and one with 6, each record citing three commits as evidence
        few, many = self.counted(2), self.counted(6)
        for label, counts in (("2 records", few), ("6 records", many)):
            with self.subTest(label):
                # When check_records read the evidence through a counting git callable
                # Then no merge-base, rev-parse or show call is made, and at most one cat-file and one rev-list call,
                # however many seats and records there are (red: today 3 + 3 + 6 calls per record)
                self.assertEqual(0, counts["merge-base"], dict(counts))
                self.assertEqual(0, counts["rev-parse"], dict(counts))
                self.assertEqual(0, counts["show"], dict(counts))
                self.assertLessEqual(counts["cat-file"], 1, dict(counts))
                self.assertLessEqual(counts["rev-list"], 1, dict(counts))
        # And the counts of the two repositories are equal for those commands (they do not grow with the records)
        for name in ("merge-base", "rev-parse", "show", "cat-file", "rev-list"):
            self.assertEqual(few[name], many[name], f"{name}: {few[name]} for 2 records, {many[name]} for 6")

    def test_only_decision_evidence_makes_no_evidence_reads(self):
        # Given a record whose seats all cite decision anchors (D-numbers), so no commit is cited
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.anchors(201)
            repo.add_record(201, "2026-01-10T00:00:00Z", red_evidence="D2012")
            git = CallCounter(repo.real_git())
            # When check_records run (the batch's "empty stdout" row: nothing to look up)
            code, output = run_check_captured(repo.root, [issue(201, "2026-02-01T00:00:00Z")], git)
            # Then there is no evidence finding for the card, no traceback, and no merge-base, rev-parse or show call
            self.assertEqual([], card_lines(output, 201))
            self.assertNotIn("Traceback", output)
            for name in ("merge-base", "rev-parse", "show"):
                self.assertEqual(0, git.counts[name], dict(git.counts))
            self.assertLessEqual(git.counts["cat-file"], 1)


class EvidenceFixtureTests(unittest.TestCase):
    """Fixtures that pin today's exact output line and exit code for each evidence outcome (characterisation: they pass on main)."""

    def check(self, repo, issues):
        code, output = run_check_captured(repo.root, issues, repo.real_git())
        self.assertNotIn("Traceback", output)
        return code, output

    def test_valid_evidence_is_accepted_whatever_form_it_is_cited_in(self):
        # Given card 201 citing three commits whose messages name Card 201, dated before the closure: by full sha, by a
        # 10-character abbreviation, and by the ref HEAD~1 (the evidence commit just before the record's own commit)
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.anchors(201)
            full = repo.evidence_commit(201, "2026-01-03T00:00:00Z")
            short = repo.evidence_commit(201, "2026-01-04T00:00:00Z")[:10]
            repo.evidence_commit(201, "2026-01-05T00:00:00Z")
            repo.add_record(201, "2026-01-10T00:00:00Z", red_evidence=full, evidence={"green": short, "ship": "HEAD~1"})
            # When the check runs with the issue closed on 2026-02-01
            code, output = self.check(repo, [issue(201, "2026-02-01T00:00:00Z")])
            # Then there is no finding about card 201 (the exit code is today's: 1, from the MOB.md the fixture does not match)
            self.assertEqual(1, code)
            self.assertEqual([], card_lines(output, 201))

    def test_unreachable_commit_is_not_a_reachable_matching_commit(self):
        # Given a real commit on a branch that is not merged into HEAD, citing Card 201, cited as the red evidence
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.anchors(201)
            repo.git("checkout", "-q", "-b", "side")
            side = repo.evidence_commit(201, "2026-01-05T00:00:00Z")
            repo.git("checkout", "-q", "main")
            repo.add_record(201, "2026-01-10T00:00:00Z", red_evidence=side)
            # When the check runs
            code, output = self.check(repo, [issue(201, "2026-02-01T00:00:00Z")])
            # Then exit 1 and exactly one line about the card: the sha is not a reachable matching commit
            self.assertEqual(1, code)
            self.assertEqual([unreachable(201, side)], card_lines(output, 201))

    def test_missing_object_or_ref_is_not_a_reachable_matching_commit(self):
        # Given red evidence that names no object: a 40-hex sha that does not exist, and a ref name that does not exist
        for value in (MISSING_SHA, "no-such-ref"):
            with self.subTest(value=value), tempfile.TemporaryDirectory() as td:
                repo = Repo(td)
                repo.anchors(201)
                repo.add_record(201, "2026-01-10T00:00:00Z", red_evidence=value)
                # When the check runs
                code, output = self.check(repo, [issue(201, "2026-02-01T00:00:00Z")])
                # Then exit 1 and exactly one line about the card, naming the value as written
                self.assertEqual(1, code)
                self.assertEqual([unreachable(201, value)], card_lines(output, 201))

    def test_blob_or_tree_cited_as_evidence_is_not_a_reachable_matching_commit(self):
        # Given red evidence that is the sha of a blob (a tracked file), and of a tree (the root tree of a commit)
        for kind, spec in (("blob", "HEAD:DRIVERS.md"), ("tree", "HEAD^{tree}")):
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as td:
                repo = Repo(td)
                repo.anchors(201)
                value = repo.git("rev-parse", spec)
                repo.add_record(201, "2026-01-10T00:00:00Z", red_evidence=value)
                # When the check runs
                code, output = self.check(repo, [issue(201, "2026-02-01T00:00:00Z")])
                # Then exit 1 and exactly one line about the card: the object is not a reachable matching commit
                self.assertEqual(1, code)
                self.assertEqual([unreachable(201, value)], card_lines(output, 201))

    def test_ambiguous_short_sha_is_not_a_reachable_matching_commit(self):
        # Given a commit cited by its 4-character abbreviation, and a blob written whose sha starts with the same 4 characters
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(Path(td) / "repo")
            repo.anchors(201)
            target = repo.evidence_commit(201, "2026-01-05T00:00:00Z")
            prefix = target[:4]
            clash = Path(td) / "clash.txt"
            clash.write_bytes(blob_with_prefix(prefix))
            self.assertTrue(repo.git("hash-object", "-w", str(clash)).startswith(prefix))
            with self.assertRaises(subprocess.CalledProcessError):  # git itself calls the abbreviation ambiguous
                repo.git("rev-parse", "--verify", "-q", prefix)
            repo.add_record(201, "2026-01-10T00:00:00Z", red_evidence=prefix)
            # When the check runs
            code, output = self.check(repo, [issue(201, "2026-02-01T00:00:00Z")])
            # Then exit 1 and exactly one line about the card: the ambiguous abbreviation is not a reachable matching commit
            self.assertEqual(1, code)
            self.assertEqual([unreachable(201, prefix)], card_lines(output, 201))

    def test_message_without_the_card_number_is_not_a_reachable_matching_commit(self):
        # Given a reachable commit whose message does not name Card 201: one with no card number, one naming Card 2011
        for message in ("work in progress", "Card 2011: another card"):
            with self.subTest(message=message), tempfile.TemporaryDirectory() as td:
                repo = Repo(td)
                repo.anchors(201)
                sha = repo.evidence_commit(201, "2026-01-05T00:00:00Z", message=message)
                repo.add_record(201, "2026-01-10T00:00:00Z", red_evidence=sha)
                # When the check runs
                code, output = self.check(repo, [issue(201, "2026-02-01T00:00:00Z")])
                # Then exit 1 and exactly one line about the card: not a reachable matching commit
                self.assertEqual(1, code)
                self.assertEqual([unreachable(201, sha)], card_lines(output, 201))

    def test_committer_date_after_issue_closure_is_reported(self):
        # Given an evidence commit with committer date 2026-03-01, a record committed 2026-01-10 and the issue closed 2026-02-01
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.anchors(201)
            sha = repo.evidence_commit(201, "2026-03-01T00:00:00Z")
            repo.add_record(201, "2026-01-10T00:00:00Z", red_evidence=sha)
            # When the check runs
            code, output = self.check(repo, [issue(201, "2026-02-01T00:00:00Z")])
            # Then exit 1 and exactly one line about the card: the evidence is dated after issue closure
            self.assertEqual(1, code)
            self.assertEqual([evidence_error(201, sha, "is dated after issue closure")], card_lines(output, 201))

    def test_committer_date_is_compared_as_an_instant_in_gits_cI_form(self):
        # Given evidence commits dated with a UTC offset (git prints %cI as 2026-02-01T00:30:00+02:00, and a UTC date as ...Z)
        cases = (
            # (committer date, closure, reported): +02:00 is 2026-01-31T22:30Z, before the closure, though its clock reads 02-01
            ("2026-02-01T00:30:00+02:00", "2026-01-31T23:00:00Z", False),
            # -01:00 is 2026-02-01T00:30Z, after the closure, though its clock reads 01-31T23:30
            ("2026-01-31T23:30:00-01:00", "2026-01-31T23:45:00Z", True),
            # the same instant as the closure is not after it
            ("2026-02-01T00:00:00+00:00", "2026-02-01T00:00:00Z", False),
        )
        for when, closed, reported in cases:
            with self.subTest(when=when, closed=closed), tempfile.TemporaryDirectory() as td:
                repo = Repo(td)
                repo.anchors(201)
                sha = repo.evidence_commit(201, when)
                self.assertRegex(repo.git("show", "-s", "--format=%cI", sha), r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(Z|[+-]\d\d:\d\d)$")
                repo.add_record(201, "2026-01-10T00:00:00Z", red_evidence=sha)
                # When the check runs
                code, output = self.check(repo, [issue(201, closed)])
                # Then the evidence is reported as dated after issue closure exactly when its instant is later
                self.assertEqual(1, code)
                expected = [evidence_error(201, sha, "is dated after issue closure")] if reported else []
                self.assertEqual(expected, card_lines(output, 201))

    def test_committer_date_before_the_previous_record_is_reported(self):
        # Given card 201's record committed 2026-02-01 and card 202's record committed after it, citing an evidence commit
        for when, reported in (("2026-01-15T00:00:00Z", True), ("2026-02-01T00:00:00Z", False)):
            with self.subTest(when=when), tempfile.TemporaryDirectory() as td:
                repo = Repo(td)
                repo.anchors(201, 202)
                repo.add_record(201, "2026-02-01T00:00:00Z", red_evidence="D2012")
                sha = repo.evidence_commit(202, when)
                repo.add_record(202, "2026-02-10T00:00:00Z", red_evidence=sha)
                # When the check runs (both issues closed in 2099)
                code, output = self.check(repo, [issue(201), issue(202)])
                # Then card 202's evidence is reported as predating Card 201's record when dated before it (not when equal)
                self.assertEqual(1, code)
                self.assertEqual([], card_lines(output, 201))
                expected = [evidence_error(202, sha, "predates Card 201's record")] if reported else []
                self.assertEqual(expected, card_lines(output, 202))

    def test_commit_cited_by_two_cards_is_reported_as_reused_whatever_form_each_cites_it_in(self):
        # Given one commit naming both Card 201 and Card 202, cited in full by card 201 and by a 10-character abbreviation by card 202
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.anchors(201, 202)
            repo.add_record(201, "2026-01-02T00:00:00Z", red_evidence="D2012")
            shared = repo.evidence_commit(201, "2026-01-05T00:00:00Z", message="Card 201 and Card 202: shared work")
            repo.add_record(202, "2026-01-06T00:00:00Z", red_evidence=shared[:10])
            (repo.root / ".mob/records/201.json").write_text(record_text(201, shared), encoding="utf-8")
            repo.commit("Card 201: cite the shared commit", "2026-01-07T00:00:00Z")
            # When the check runs
            code, output = self.check(repo, [issue(201), issue(202)])
            # Then card 202's citation is reported as reused by Card 201 (the same object in two spellings), and card 201's is not
            self.assertEqual(1, code)
            self.assertEqual([], card_lines(output, 201))
            self.assertEqual([evidence_error(202, shared[:10], "is reused by Card 201")], card_lines(output, 202))

    def test_a_record_citing_its_own_commit_is_reported(self):
        # Given card 201's record, whose red evidence is HEAD~1, added in a commit that a later commit follows (so HEAD~1 is the adding commit)
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.anchors(201)
            repo.add_record(201, "2026-01-10T00:00:00Z", red_evidence="HEAD~1")
            (repo.root / "later.txt").write_text("later\n", encoding="utf-8")
            repo.commit("Card 201: later work", "2026-01-11T00:00:00Z")
            # When the check runs
            code, output = self.check(repo, [issue(201, "2026-02-01T00:00:00Z")])
            # Then the evidence is the record's own commit (resolved to the same full sha as the adding commit's)
            self.assertEqual(1, code)
            self.assertEqual([evidence_error(201, "HEAD~1", "is the record's own commit")], card_lines(output, 201))


class EvidenceHostileInputTests(unittest.TestCase):
    """Correction 1's hostile-input list: the unknown file, the repeated record and the reordered records."""

    def test_unknown_files_under_the_records_folder_are_ignored(self):
        # Given files under .mob/records/ that are not card records (a non-card json, a four-digit name, a backup, a card folder)
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.anchors(201)
            records = repo.root / ".mob/records"
            (records / "NOTES.json").write_text("{}", encoding="utf-8")
            (records / "1000.json").write_text("{}", encoding="utf-8")
            (records / "201.json.bak").write_text("{}", encoding="utf-8")
            (records / "201").mkdir()
            (records / "201/notes.md").write_text("notes\n", encoding="utf-8")
            repo.commit("unknown files under the records folder", "2026-01-05T00:00:00Z")
            repo.add_record(201, "2026-01-10T00:00:00Z", red_evidence=MISSING_SHA)
            # When the check runs
            code, output = run_check_captured(repo.root, [issue(201, "2026-02-01T00:00:00Z")], repo.real_git())
            # Then exit 1 with the card's one evidence line, no traceback, no KeyError and no line about the unknown files
            self.assertEqual(1, code)
            self.assertNotIn("Traceback", output)
            self.assertEqual([unreachable(201, MISSING_SHA)], card_lines(output, 201))
            for needle in ("NOTES", "1000", ".bak", "KeyError"):
                self.assertNotIn(needle, output)

    def test_repeated_record_keeps_the_earliest_adding_commit_and_date(self):
        # Given card 201's record added on 2026-01-02, deleted on 2026-01-03 and added again on 2026-02-01, the issue closed 2026-01-15
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.anchors(201)
            first = repo.add_record(201, "2026-01-02T00:00:00Z", red_evidence="D2012")
            repo.git("rm", "-q", ".mob/records/201.json")
            deleted = repo.commit("Card 201: delete the record", "2026-01-03T00:00:00Z")
            repo.add_record(201, "2026-02-01T00:00:00Z", red_evidence=first, evidence={"green": deleted})
            # When the check runs
            code, output = run_check_captured(repo.root, [issue(201, "2026-01-15T00:00:00Z")], repo.real_git())
            # Then the record's commit is the earliest adding commit: the red evidence (that commit) is the record's own commit,
            # and the record is not "first committed after issue closure" (the second adding commit is dated after the closure)
            self.assertEqual(1, code)
            self.assertNotIn("Traceback", output)
            self.assertEqual([evidence_error(201, first, "is the record's own commit")], card_lines(output, 201))

    def test_records_committed_out_of_card_order_are_compared_in_history_order(self):
        # Given card 202's record committed (2026-01-02) before card 201's (2026-02-01), and card 201's evidence dated 2026-01-01
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.anchors(201, 202)
            evidence = repo.evidence_commit(201, "2026-01-01T00:00:00Z")
            repo.add_record(202, "2026-01-02T00:00:00Z", red_evidence="D2022")
            repo.add_record(201, "2026-02-01T00:00:00Z", red_evidence=evidence)
            # When the check runs (both issues closed in 2099)
            code, output = run_check_captured(repo.root, [issue(201), issue(202)], repo.real_git())
            # Then the previous record is the one earlier in history (card 202, not the lower card number): card 201's evidence
            # predates Card 202's record, and card 202 has no finding
            self.assertEqual(1, code)
            self.assertNotIn("Traceback", output)
            self.assertEqual([evidence_error(201, evidence, "predates Card 202's record")], card_lines(output, 201))
            self.assertEqual([], card_lines(output, 202))


class EvidenceGitFailureTests(unittest.TestCase):
    def build(self, td):
        repo = Repo(td)
        repo.anchors(201)
        sha = repo.evidence_commit(201, "2026-01-05T00:00:00Z")
        repo.add_record(201, "2026-01-10T00:00:00Z", red_evidence=sha)
        return repo

    def test_failing_ancestry_map_is_reported_as_unreadable_input(self):
        # Given a git callable whose rev-list (the ancestry map) fails with a RuntimeError, and with an OSError
        for error in (RuntimeError("rev-list failed"), OSError("rev-list gone")):
            with self.subTest(error=type(error).__name__), tempfile.TemporaryDirectory() as td:
                repo = self.build(td)
                git = CallCounter(repo.real_git(), fail={"rev-list": error})
                # When the check runs
                code, output = run_check_captured(repo.root, [issue(201, "2026-02-01T00:00:00Z")], git)
                # Then exit 1, no traceback, and the check reports it could not read its input, naming the error
                self.assertEqual(1, code)
                self.assertNotIn("Traceback", output)
                self.assertIn(f"::error::mob-process: check could not read its input: {error!r}", output.splitlines())

    def test_failing_evidence_batch_is_contained(self):
        # Given a git callable whose cat-file (the evidence batch) fails (RuntimeError, CalledProcessError, OSError); today no cat-file
        # call is made, so this passes vacuously on main and pins the table's "clean error containment" rows for the green
        for error in (RuntimeError("cat-file failed"), subprocess.CalledProcessError(128, ["git", "cat-file"]), OSError("cat-file gone")):
            with self.subTest(error=type(error).__name__), tempfile.TemporaryDirectory() as td:
                repo = self.build(td)
                git = CallCounter(repo.real_git(), fail={"cat-file": error})
                # When the check runs
                code, output = run_check_captured(repo.root, [issue(201, "2026-02-01T00:00:00Z")], git)
                # Then exit 1, no traceback, and every line is a check annotation
                self.assertEqual(1, code)
                self.assertNotIn("Traceback", output)
                self.assertTrue(all(line.startswith("::error::mob-process: ") for line in output.splitlines()), output)


# ---------------------------------------------------------------------------------------------------------------------
# Boundary test B1 (ctx-536r3, slice Note 3): an annotated tag cited as evidence.
#
# Note 3 expected today's check to compare the TAG OBJECT's sha (from rev-parse) in the own-commit and reuse comparisons,
# while the message and date come from the tag's commit.  The real attempt on main's scripts/mob_process.py (D314 (c))
# shows more: `git show -s --format=%cI <annotated tag>` prints the tag's header (`tag <name>`, `Tagger: ...`, the tag
# message) before the commit's date, so `datetime.fromisoformat` raises ValueError after the own-commit comparison and
# before the reuse comparison.  run_check does not catch it: the whole check ends with one "could not read its input"
# line carrying that header text, and no own-commit or reuse line is printed for any card.
# B1 pins that output and exit code.  It passes on main's check and fails on b1a9a69 (the second green peels the tag
# to its commit, so it prints the own-commit and reuse findings instead); the green fix makes b1a9a69 match main again.
# ---------------------------------------------------------------------------------------------------------------------
class AnnotatedTagEvidenceBoundaryTests(unittest.TestCase):
    def tag(self, repo, name, target):
        repo.git("tag", "-a", name, "-m", f"annotated {name}", target, date="2026-01-20T00:00:00Z")
        self.assertEqual("tag", repo.git("cat-file", "-t", name), "the tag is an annotated tag object, not the commit")
        self.assertNotEqual(repo.git("rev-parse", target), repo.git("rev-parse", name))
        return repo.git("rev-parse", f"{name}^{{commit}}")

    def todays_lines(self, repo, issues, name, commit_sha):
        """Run the check; assert today's whole-check abort on the tag's header text, and that no card finding is printed."""
        code, output = run_check_captured(repo.root, issues, repo.real_git())
        self.assertNotIn("Traceback", output)
        committed = repo.git("show", "-s", "--format=%cI", commit_sha)
        # the check swaps a trailing Z for +00:00 before parsing, so the date inside the error text ends in +00:00
        header = f"tag {name}\nTagger: Mob <mob@example.com>\n\nannotated {name}\n{committed.replace('Z', '+00:00')}"
        expected = f"::error::mob-process: check could not read its input: {ValueError(f'Invalid isoformat string: {header!r}')!r}"
        lines = output.splitlines()
        self.assertEqual(1, code)
        self.assertEqual(1, lines.count(expected), output)
        self.assertEqual([], [line for line in lines if "is the record's own commit" in line or "is reused by" in line])
        for card in (201, 202):
            self.assertEqual([], card_lines(output, card))

    def test_b1_annotated_tag_cited_as_evidence_keeps_todays_own_commit_and_reuse_results(self):
        # Given (B1, Note 3) card 201's record, whose red seat cites an annotated tag that points at the record's own adding commit
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.anchors(201)
            adding = repo.add_record(201, "2026-01-10T00:00:00Z", red_evidence="own-tag")
            self.assertEqual(adding, self.tag(repo, "own-tag", "HEAD"))
            # When the check runs (the issue closed in 2099)
            # Then today's check prints exit 1 and one line "could not read its input: ValueError(...)" naming the tag's header
            # text, and no "is the record's own commit" line (red on b1a9a69, which prints that line for evidence own-tag)
            self.todays_lines(repo, [issue(201)], "own-tag", adding)

        # And given a second card, card 202, that cites the same tag's commit by its plain sha (the commit names both cards)
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.anchors(201, 202)
            repo.add_record(201, "2026-01-02T00:00:00Z", red_evidence="shared-tag")
            shared = repo.evidence_commit(201, "2026-01-05T00:00:00Z", message="Card 201 and Card 202: shared work")
            self.assertEqual(shared, self.tag(repo, "shared-tag", shared))
            repo.add_record(202, "2026-01-06T00:00:00Z", red_evidence=shared)
            # When the check runs
            # Then the same exit code and line, and no "is reused by" line (red on b1a9a69, which reports Card 202's reuse of Card 201)
            self.todays_lines(repo, [issue(201), issue(202)], "shared-tag", shared)

        # And given the tag cited in both cards
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.anchors(201, 202)
            repo.add_record(201, "2026-01-02T00:00:00Z", red_evidence="shared-tag")
            shared = repo.evidence_commit(201, "2026-01-05T00:00:00Z", message="Card 201 and Card 202: shared work")
            self.assertEqual(shared, self.tag(repo, "shared-tag", shared))
            repo.add_record(202, "2026-01-06T00:00:00Z", red_evidence="shared-tag")
            # When the check runs
            # Then again the same exit code and line (card 201's read of the tag aborts the check before card 202 is reached)
            self.todays_lines(repo, [issue(201), issue(202)], "shared-tag", shared)


# ---------------------------------------------------------------------------------------------------------------------
# Boundary tests BT1, BT2 and BT3 (ctx-536r3), asked for by QA's review (.mob/records/536/review.md, "Boundary tests asked
# for").  Each pins today's output, so each passes on main's check and on 59a3d04, and fails on the review's mutant for its
# row (R1, R5 and D3).
# ---------------------------------------------------------------------------------------------------------------------
class ReviewBoundaryTests(unittest.TestCase):
    def check(self, repo, issues):
        code, output = run_check_captured(repo.root, issues, repo.real_git())
        self.assertNotIn("Traceback", output)
        self.assertEqual(1, code)  # today's exit code on these fixtures (the MOB.md they lack)
        return output

    def test_bt1_a_record_renamed_over_a_deleted_one_keeps_the_follow_walks_first_commit(self):
        # Given (BT1, QA's review, criterion 2, mutant R1) a temporary repository where .mob/records/draft-201.json (card 201's
        # record) is committed on 2026-01-02, a different .mob/records/201.json on 2026-01-03 and deleted on 2026-01-04, and the
        # draft is renamed with git mv to .mob/records/201.json on 2026-01-05; the record cites the draft's adding commit as its red
        # evidence and the 2026-01-03 commit as its green evidence (both messages name Card 201; cited by lightweight tag, since a
        # record cannot hold the sha of its own adding commit)
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.anchors(201)
            draft = repo.add_record(201, "2026-01-02T00:00:00Z", name="draft-201", red_evidence="draft-add", evidence={"green": "second-add"})
            (repo.root / ".mob/records/201.json").write_text(record_text(201, "D1"), encoding="utf-8")
            second = repo.commit("Card 201: an earlier 201.json", "2026-01-03T00:00:00Z")
            repo.git("rm", "-q", ".mob/records/201.json")
            repo.commit("Card 201: remove the earlier 201.json", "2026-01-04T00:00:00Z")
            repo.git("mv", ".mob/records/draft-201.json", ".mob/records/201.json")
            repo.commit("Card 201: rename the draft into place", "2026-01-05T00:00:00Z")
            repo.git("tag", "draft-add", draft); repo.git("tag", "second-add", second)
            self.assertEqual(draft, repo.git("log", "--diff-filter=A", "--follow", "--format=%H", "--", ".mob/records/201.json").splitlines()[-1])
            # When the check runs (the issue closed in 2099)
            output = self.check(repo, [issue(201)])
            # Then exactly one own-commit line for card 201, naming the draft's adding commit (the one --follow gives), and none for
            # the 2026-01-03 commit (red on R1, which names that commit as the record's own)
            self.assertEqual([evidence_error(201, "draft-add", "is the record's own commit")], card_lines(output, 201))

    def test_bt2_a_deleted_record_is_not_the_previous_record(self):
        # Given (BT2, QA's review, criterion 1, mutant R5; the hostile "repeated" input) card 202's record committed on 2026-01-02, a
        # commit naming Card 203 on 2026-01-03, card 201's record committed on 2026-01-05 and deleted on 2026-01-06, and card 203's
        # record committed on 2026-01-10 citing the 2026-01-03 commit as its red evidence; issues 202 and 203 closed in 2099
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.anchors(201, 202, 203)
            repo.add_record(202, "2026-01-02T00:00:00Z", red_evidence="D2022")
            cited = repo.evidence_commit(203, "2026-01-03T00:00:00Z")
            repo.add_record(201, "2026-01-05T00:00:00Z", red_evidence="D2012")
            repo.git("rm", "-q", ".mob/records/201.json")
            repo.commit("Card 201: delete the record", "2026-01-06T00:00:00Z")
            repo.add_record(203, "2026-01-10T00:00:00Z", red_evidence=cited)
            # When the check runs
            output = self.check(repo, [issue(202), issue(203)])
            # Then there is no line about card 203: its previous record is card 202's, since the deleted record of card 201 is not
            # counted, as on main (red on R5, which prints "Card 203 evidence <sha> predates Card 201's record")
            self.assertEqual([], card_lines(output, 203))

    def test_bt3_evidence_is_dated_by_the_committer_not_the_author(self):
        # Given (BT3, QA's review, criterion 1, mutant D3) a commit naming Card 201 with author date 2026-01-05T00:00:00Z and
        # committer date 2026-03-01T00:00:00Z, cited as red evidence by card 201's record committed on 2026-01-10, the issue closed
        # on 2026-02-01
        with tempfile.TemporaryDirectory() as td:
            repo = Repo(td)
            repo.anchors(201)
            (repo.root / "evidence").mkdir()
            (repo.root / "evidence/201-dates.txt").write_text("dates\n", encoding="utf-8")
            repo.git("add", "-A")
            env = dict(os.environ, GIT_AUTHOR_DATE="2026-01-05T00:00:00Z", GIT_COMMITTER_DATE="2026-03-01T00:00:00Z")
            subprocess.run(["git", "commit", "-q", "-m", "Card 201: evidence with two dates"], cwd=repo.root, env=env, check=True,
                           capture_output=True, text=True)
            sha = repo.git("rev-parse", "HEAD")
            self.assertEqual("2026-01-05", repo.git("show", "-s", "--format=%aI", sha)[:10])
            self.assertEqual("2026-03-01", repo.git("show", "-s", "--format=%cI", sha)[:10])
            repo.add_record(201, "2026-01-10T00:00:00Z", red_evidence=sha)
            # When the check runs
            output = self.check(repo, [issue(201, "2026-02-01T00:00:00Z")])
            # Then exactly one line about the card's evidence: dated after issue closure, the committer's date (red on D3, which
            # reads the author's date and prints nothing)
            self.assertEqual([evidence_error(201, sha, "is dated after issue closure")], card_lines(output, 201))


if __name__ == "__main__":
    unittest.main()
