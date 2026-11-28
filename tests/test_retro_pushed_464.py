import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check-retro-pushed.py"
CHECKLIST = ROOT / "checklists" / "done-retro.md"
SCRIPT_NAME = "scripts/check-retro-pushed.py"
NEW_CHECKLIST_LINE = (
    "- A retro is not complete until its commit is on origin/main. "
    "Evidence: `scripts/check-retro-pushed.py`. Card: #464"
)
# checklists/done-retro.md as it stood before card 464 (the design appends one line and changes none).
EXISTING_CHECKLIST_LINES = [
    "# Card Done and retro",
    "",
    "When: after the card's last commit is pushed, before the next card starts.",
    "",
    "- Flow numbers: commit-to-live median and p90, waits, minutes lost by cause. Gate: `mob_process.py pushed-retros` (the metrics are present). Evidence: the retro's flow metrics. Card: #41",
    "- The four areas (individual, team, organization, product) each say something real about this card. Gate: `mob_process.py pushed-retros`",
    "- The constraint is named from data, with the focusing step applied and its measured effect. Evidence: the retro's Constraint line. Card: #17",
    "- Journey walks: the persona's journey walked end to end on the live product. Evidence: the committed walk notes.",
    "- Trust rungs are reviewed with evidence. Evidence: the retro's review of each seat's rung against its lines in `.mob/records/trust-ladder.jsonl`.",
    "- The Model allocation review: per seat, the declared against actual service and model or size, the outcome signals (first-pass review verdict, blocking findings caught or missed, rework cycles, timeouts or crashes, wall time, quota used where readable) and a keep, upsize or downsize call. Evidence: the retro's Model allocation review section and the seat log rows for the card. Card: #52",
    "- The model-selection guide is updated only by Decider (the Decider item below applies): each row a hypothesis with a metric, a counter-metric, a sample size and an expiry. Evidence: the Decider record that adopted or revised the guide, or the retro's line that no row changed. Card: #52",
    "- One Decider pick, with its tally pasted (or `none: <reason>`). Gate: `mob_process.py pushed-retros` (a tally is required only when the retro cites the Decider). Evidence: `scripts/check-retro-pick.py` and the tally in the retro. Card: #23",
    "- The inbox is read, with inbox_open.py's own result line. Gate: `mob_process.py pushed-retros`",
    "- Every open finding is addressed. Gate: `mob_process.py record`",
    "- Keep or remove each member added mid-card; removal happens only here. Gate: `mob_process.py record`",
    "- The value re-rank is posted, with a reason per card. Evidence: the posted ranked list. Card: #33",
    "- A template card is filed for any change that isn't product-specific. Evidence: the Mob Board card linked from the retro.",
    "- Any Decider run at the retro follows `checklists/decider.md`. Evidence: the Decider record.",
    "- Every retro follow-up is a #id or none: <reason>. Evidence: `scripts/check-retro-followups.py`. Card: #463",
]

AUTHOR_ENV = {
    "GIT_AUTHOR_NAME": "Test",
    "GIT_AUTHOR_EMAIL": "test@example.com",
    "GIT_COMMITTER_NAME": "Test",
    "GIT_COMMITTER_EMAIL": "test@example.com",
    "GIT_AUTHOR_DATE": "2026-11-28T12:00:00Z",
    "GIT_COMMITTER_DATE": "2026-11-28T12:00:00Z",
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
}


def retro_text(date="2026-11-27", body="first"):
    return "# Retro: card 9001 (a fixture)\n\nCards: 9001\n\nDate: %s\n\n%s\n" % (date, body)


class RetroPushedCheckTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.tmp = Path(temporary.name).resolve()

    # --- fixture helpers: every git call is `git -C <path>` with <path> inside the temporary directory ---

    def inside_tmp(self, path):
        resolved = Path(path).resolve()
        return resolved == self.tmp or self.tmp in resolved.parents

    def git(self, repo, *args):
        if not self.inside_tmp(repo):
            raise RuntimeError("git called outside the temporary directory: %s" % repo)
        env = dict(os.environ)
        env.update(AUTHOR_ENV)
        done = subprocess.run(
            ["git", "-C", str(repo), *args], env=env, text=True, capture_output=True, check=False
        )
        if done.returncode != 0:
            raise RuntimeError("git %s failed: %s" % (" ".join(args), done.stderr))
        return done.stdout.strip()

    def push_main(self, repo):
        """`git push origin main`, only after proving repo and origin are both inside the temporary directory."""
        if not self.inside_tmp(repo):
            raise RuntimeError("refusing to push: %s is outside the temporary directory" % repo)
        url = self.git(repo, "remote", "get-url", "origin")
        if "://" in url or "@" in url or not Path(url).is_absolute() or not self.inside_tmp(url):
            raise RuntimeError("refusing to push: origin is not a local path inside the temporary directory: %s" % url)
        self.git(repo, "push", "origin", "main")

    def make_work(self, name="work", with_origin=True):
        """A repository on main with one seed commit; origin is a local bare repository when with_origin."""
        work = self.tmp / name
        work.mkdir()
        self.git(work, "init", "-b", "main")
        self.git(work, "config", "user.name", "Test")
        self.git(work, "config", "user.email", "test@example.com")
        (work / "docs" / "retros").mkdir(parents=True)
        (work / "README.md").write_text("seed\n", encoding="utf-8", newline="")
        self.git(work, "add", "README.md")
        self.git(work, "commit", "-m", "seed")
        if with_origin:
            origin = self.tmp / (name + "-origin.git")
            origin.mkdir()
            self.git(origin, "init", "--bare", "-b", "main")
            self.git(work, "remote", "add", "origin", str(origin))
        return work

    def commit_retro(self, work, name="card-9001-2026-11-27.md", text=None, message="retro"):
        path = work / "docs" / "retros" / name
        path.write_text(text if text is not None else retro_text(), encoding="utf-8", newline="")
        self.git(work, "add", str(path))
        self.git(work, "commit", "-m", message)
        return path

    def newest_commit(self, work, path):
        return self.git(work, "log", "-n", "1", "--format=%H", "--", str(path))

    def seeded_work(self):
        """A repository whose seed commit is already on origin/main (so refs/remotes/origin/main exists)."""
        work = self.make_work()
        self.push_main(work)
        return work

    def run_script(self, *arguments, env=None):
        self.assertTrue(SCRIPT.is_file(), "scripts/check-retro-pushed.py does not exist yet")
        return subprocess.run(
            [sys.executable, str(SCRIPT), *arguments],
            text=True,
            capture_output=True,
            check=False,
            cwd=str(self.tmp),
            env=env,
        )

    def lines(self, text):
        return text.replace("\r\n", "\n").splitlines()

    # Criterion 1: pushed or not, and local git only

    def test_unpushed_retro_exits_1_naming_the_retro_and_its_commit(self):
        # Given a temporary repository whose origin is a local bare repository, with the seed pushed
        # and a retro committed on main afterwards but not pushed
        work = self.seeded_work()
        path = self.commit_retro(work)
        commit = self.newest_commit(work, path)

        # When the checker runs on the retro before any push
        result = self.run_script("--root", str(work), str(path))

        # Then it exits 1 with the not-reachable line on stderr naming the retro and its commit
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn("%s:%s: not reachable from origin/main" % (path, commit), self.lines(result.stderr))
        self.assertNotIn("pushed to origin/main", result.stdout)

    def test_pushed_retro_exits_0_with_the_pushed_line_on_stdout(self):
        # Given the same repository after `git push origin main` (run inside the temporary directory)
        work = self.seeded_work()
        path = self.commit_retro(work)
        commit = self.newest_commit(work, path)
        self.push_main(work)

        # When the checker runs on the retro
        result = self.run_script("--root", str(work), str(path))

        # Then it exits 0 and prints the pushed line on stdout and nothing on stderr
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertEqual(["%s:%s: pushed to origin/main" % (path, commit)], self.lines(result.stdout))
        self.assertEqual("", result.stderr)

    def test_one_unpushed_retro_among_pushed_ones_exits_1_and_reports_each(self):
        # Given two retros, the first pushed and the second committed after the push
        work = self.seeded_work()
        first = self.commit_retro(work, name="card-9001-2026-11-27.md")
        self.push_main(work)
        second = self.commit_retro(work, name="card-9002-2026-11-27.md", text=retro_text(body="second"))
        first_commit = self.newest_commit(work, first)
        second_commit = self.newest_commit(work, second)

        # When the checker runs on both
        result = self.run_script("--root", str(work), str(first), str(second))

        # Then it exits 1, with the pushed line for the first and the not-reachable line for the second
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn("%s:%s: pushed to origin/main" % (first, first_commit), self.lines(result.stdout))
        self.assertIn("%s:%s: not reachable from origin/main" % (second, second_commit), self.lines(result.stderr))

    def test_script_source_runs_no_fetch_ls_remote_or_gh(self):
        # Given the checker's source
        self.assertTrue(SCRIPT.is_file(), "scripts/check-retro-pushed.py does not exist yet")
        source = SCRIPT.read_text(encoding="utf-8").lower()

        # When it is searched for a network call
        # Then it holds no "fetch", no "ls-remote" and no gh call (the word gh)
        self.assertNotIn("fetch", source)
        self.assertNotIn("ls-remote", source)
        self.assertIsNone(re.search(r"\bgh\b", source), "the source must not call gh")

    def test_git_commands_run_by_the_checker_include_no_fetch_or_ls_remote(self):
        # Given a pushed retro and git tracing switched on for the checker's own run
        work = self.seeded_work()
        path = self.commit_retro(work)
        self.push_main(work)
        trace = self.tmp / "git-trace.txt"
        env = dict(os.environ)
        env["GIT_TRACE"] = str(trace)

        # When the checker runs
        result = self.run_script("--root", str(work), str(path), env=env)

        # Then it exits 0 and the git trace shows git was used (the ref was read) but never fetch or ls-remote
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        traced = trace.read_text(encoding="utf-8", errors="replace") if trace.exists() else ""
        self.assertIn("git", traced, "the checker must read the ref through git")
        self.assertNotIn("fetch", traced)
        self.assertNotIn("ls-remote", traced)

    # Criterion 2: a later edit, and every way of not being able to tell

    def test_retro_edited_and_committed_after_the_push_exits_1(self):
        # Given a retro pushed, then edited and committed again
        work = self.seeded_work()
        path = self.commit_retro(work)
        self.push_main(work)
        self.commit_retro(work, text=retro_text(body="edited after the push"), message="edit retro")
        newest = self.newest_commit(work, path)

        # When the checker runs on the retro
        result = self.run_script("--root", str(work), str(path))

        # Then it exits 1 because its newest commit is not on origin/main
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn("%s:%s: not reachable from origin/main" % (path, newest), self.lines(result.stderr))

    def test_no_origin_remote_exits_1_cannot_tell(self):
        # Given a repository with a committed retro and no origin remote
        work = self.make_work(with_origin=False)
        path = self.commit_retro(work)
        commit = self.newest_commit(work, path)

        # When the checker runs on the retro
        result = self.run_script("--root", str(work), str(path))

        # Then it exits 1 with the cannot-tell line (never 0) naming the retro and its commit
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual(["%s:%s: cannot tell: no origin remote" % (path, commit)], self.lines(result.stderr))
        self.assertEqual("", result.stdout)

    def test_origin_without_refs_remotes_origin_main_exits_1_cannot_tell(self):
        # Given an origin remote (a local bare repository) that was never pushed to, so no refs/remotes/origin/main
        work = self.make_work()
        path = self.commit_retro(work)
        commit = self.newest_commit(work, path)

        # When the checker runs on the retro
        result = self.run_script("--root", str(work), str(path))

        # Then it exits 1 with the cannot-tell line for the missing ref
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual(
            ["%s:%s: cannot tell: no refs/remotes/origin/main" % (path, commit)], self.lines(result.stderr)
        )
        self.assertEqual("", result.stdout)

    def test_retro_with_no_commit_yet_exits_1_cannot_tell_with_a_dash_commit(self):
        # Given an origin with the ref present and a retro file that was never committed
        work = self.seeded_work()
        path = work / "docs" / "retros" / "card-9001-2026-11-27.md"
        path.write_text(retro_text(), encoding="utf-8", newline="")

        # When the checker runs on the retro
        result = self.run_script("--root", str(work), str(path))

        # Then it exits 1 with "-" in place of the commit
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual(["%s:-: cannot tell: retro has no commit yet" % path], self.lines(result.stderr))

    def test_path_outside_the_repository_exits_1_cannot_tell(self):
        # Given a retro file in another temporary directory, outside the --root repository
        work = self.seeded_work()
        elsewhere = self.tmp / "elsewhere"
        elsewhere.mkdir()
        path = elsewhere / "card-9001-2026-11-27.md"
        path.write_text(retro_text(), encoding="utf-8", newline="")

        # When the checker runs on it with --root set to the repository
        result = self.run_script("--root", str(work), str(path))

        # Then it exits 1 with a dash commit and "path outside repository"
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual(["%s:-: cannot tell: path outside repository" % path], self.lines(result.stderr))

    def test_default_root_is_the_scripts_own_repository_so_a_temporary_path_is_outside_it(self):
        # Given a retro file in a temporary directory and no --root argument
        elsewhere = self.tmp / "elsewhere"
        elsewhere.mkdir()
        path = elsewhere / "card-9001-2026-11-27.md"
        path.write_text(retro_text(), encoding="utf-8", newline="")

        # When the checker runs on it
        result = self.run_script(str(path))

        # Then the root defaulted to the script's repository, so it exits 1 with "path outside repository"
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual(["%s:-: cannot tell: path outside repository" % path], self.lines(result.stderr))

    def test_git_executable_missing_exits_1_cannot_tell(self):
        # Given a repository and a PATH that holds no git executable
        work = self.seeded_work()
        path = self.commit_retro(work)
        empty = self.tmp / "empty-bin"
        empty.mkdir()
        env = {key: value for key, value in os.environ.items() if key.upper() != "PATH"}
        env["PATH"] = str(empty)

        # When the checker runs on the retro
        result = self.run_script("--root", str(work), str(path), env=env)

        # Then it exits 1 with a dash commit and "git executable not found"
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual(["%s:-: cannot tell: git executable not found" % path], self.lines(result.stderr))

    # Criterion 3: which retros, and the checklist line

    def test_no_argument_checks_a_retro_dated_2026_11_27_and_exits_1_when_it_is_unpushed(self):
        # Given an unpushed retro dated 2026-11-27 (the cutoff) in <root>/docs/retros
        work = self.seeded_work()
        path = self.commit_retro(work, name="card-9001-2026-11-27.md", text=retro_text(date="2026-11-27"))
        commit = self.newest_commit(work, path)

        # When the checker runs with no retro argument
        result = self.run_script("--root", str(work))

        # Then it checks that retro and exits 1 naming it
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn("%s:%s: not reachable from origin/main" % (path, commit), self.lines(result.stderr))

    def test_no_argument_skips_a_retro_dated_2026_11_26(self):
        # Given an unpushed retro dated 2026-11-26 (the day before the cutoff)
        work = self.seeded_work()
        path = self.commit_retro(work, name="card-9001-2026-11-26.md", text=retro_text(date="2026-11-26"))

        # When the checker runs with no retro argument
        result = self.run_script("--root", str(work))

        # Then it checks nothing: it exits 0 and never names the old retro
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertNotIn(path.name, result.stdout + result.stderr)

    def test_no_argument_checks_only_the_cutoff_retro_when_old_and_new_are_both_unpushed(self):
        # Given unpushed retros dated 2026-11-26 and 2026-11-27
        work = self.seeded_work()
        old = self.commit_retro(work, name="card-9001-2026-11-26.md", text=retro_text(date="2026-11-26"))
        new = self.commit_retro(work, name="card-9002-2026-11-27.md", text=retro_text(date="2026-11-27", body="new"))

        # When the checker runs with no retro argument
        result = self.run_script("--root", str(work))

        # Then it exits 1 naming only the 2026-11-27 retro
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        output = result.stdout + result.stderr
        self.assertIn(str(new), output)
        self.assertNotIn(old.name, output)

    def test_a_path_argument_is_checked_whatever_its_date(self):
        # Given an unpushed retro dated 2026-11-26
        work = self.seeded_work()
        path = self.commit_retro(work, name="card-9001-2026-11-26.md", text=retro_text(date="2026-11-26"))
        commit = self.newest_commit(work, path)

        # When the checker runs with that path as an argument
        result = self.run_script("--root", str(work), str(path))

        # Then it is checked despite the date: exit 1 naming the retro and its commit
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn("%s:%s: not reachable from origin/main" % (path, commit), self.lines(result.stderr))

    def test_done_retro_checklist_holds_the_design_line_naming_the_script_as_evidence(self):
        # Given checklists/done-retro.md
        lines = CHECKLIST.read_text(encoding="utf-8").splitlines()

        # When it is searched for the design's line
        # Then the line is present exactly once, and it is the only line naming the script
        self.assertEqual(1, lines.count(NEW_CHECKLIST_LINE), "the design's checklist line is missing")
        named = [line for line in lines if SCRIPT_NAME in line]
        self.assertEqual([NEW_CHECKLIST_LINE], named)
        self.assertIn("Evidence: `" + SCRIPT_NAME + "`", NEW_CHECKLIST_LINE)

    def test_done_retro_checklist_keeps_every_existing_line_unchanged(self):
        # Given checklists/done-retro.md
        lines = CHECKLIST.read_text(encoding="utf-8").splitlines()

        # When the design's new line is taken out
        remaining = [line for line in lines if line != NEW_CHECKLIST_LINE]

        # Then what remains is exactly the file as it stood before card 464, in order
        self.assertEqual(EXISTING_CHECKLIST_LINES, remaining)
        # And the design's line is appended after them (the design appends at the end)
        self.assertEqual(NEW_CHECKLIST_LINE, lines[-1] if lines else None)

    # Boundary tests B1 to B3 (declared in slice Amendment 1; they pass on arrival by design and are proven by the mutations they catch)

    def test_b1_a_ref_git_cannot_compare_with_exits_1_cannot_tell_with_the_commit(self):
        # B1 (mutations M10, M11, M12, M18, M30)
        # Given a repository with a local bare origin, the seed pushed, a retro committed after it, and
        # refs/remotes/origin/main pointed at a blob, so rev-parse succeeds but merge-base --is-ancestor exits 128
        work = self.seeded_work()
        path = self.commit_retro(work)
        commit = self.newest_commit(work, path)
        blob = self.git(work, "hash-object", "-w", str(path))
        self.git(work, "update-ref", "refs/remotes/origin/main", blob)

        # When the checker runs on the retro
        result = self.run_script("--root", str(work), str(path))

        # Then it exits 1 (never 0) with exactly the sixth cannot-tell reason and the commit, and stdout is empty
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual(
            ["%s:%s: cannot tell: cannot compare with refs/remotes/origin/main" % (path, commit)],
            self.lines(result.stderr),
        )
        self.assertEqual("", result.stdout)

    def test_b2_the_date_line_wins_over_the_file_name_and_an_undated_retro_is_skipped(self):
        # B2 (mutations M50, M62, M51)
        # Given two unpushed retros: card-9001-2026-11-26.md whose Date: line says 2026-11-27,
        # and notes.md with no Date: line and no date in its name
        work = self.seeded_work()
        dated = self.commit_retro(work, name="card-9001-2026-11-26.md", text=retro_text(date="2026-11-27"))
        notes = self.commit_retro(
            work, name="notes.md", text="# Notes\n\nNo date line here.\n", message="notes"
        )
        commit = self.newest_commit(work, dated)

        # When the checker runs with --root and no retro argument
        result = self.run_script("--root", str(work))

        # Then it exits 1 naming only the Date:-line retro, and notes.md is named nowhere
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual(["%s:%s: not reachable from origin/main" % (dated, commit)], self.lines(result.stderr))
        self.assertNotIn(notes.name, result.stdout + result.stderr)

    def test_b3_the_root_default_is_the_folder_above_the_scripts_folder(self):
        # B3 (mutations M56, M57)
        # Given a repository with a local bare origin, the seed pushed, an unpushed retro dated 2026-11-27,
        # and copies of the two scripts in <work>/scripts/
        work = self.seeded_work()
        path = self.commit_retro(work, name="card-9001-2026-11-27.md", text=retro_text(date="2026-11-27"))
        commit = self.newest_commit(work, path)
        scripts = work / "scripts"
        scripts.mkdir()
        for name in ("check-retro-pushed.py", "check-retro-followups.py"):
            (scripts / name).write_bytes((ROOT / "scripts" / name).read_bytes())

        # When that copy runs with no --root and no argument, from the temporary directory (not <work>)
        result = subprocess.run(
            [sys.executable, str(scripts / "check-retro-pushed.py")],
            text=True,
            capture_output=True,
            check=False,
            cwd=str(self.tmp),
        )

        # Then it exits 1 and names the retro under <work>, so the default root is <work>
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual(["%s:%s: not reachable from origin/main" % (path, commit)], self.lines(result.stderr))


if __name__ == "__main__":
    unittest.main()
