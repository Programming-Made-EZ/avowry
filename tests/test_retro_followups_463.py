import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check-retro-followups.py"
CHECKLIST = ROOT / "checklists" / "done-retro.md"
SCRIPT_NAME = "scripts/check-retro-followups.py"
HEADING = "## Named limits and follow-ups"


def retro(section_lines, heading=HEADING, date="2026-11-27"):
    """A fixture retro: a title, a Date line, then the section (or none when heading is None)."""
    lines = ["# Retro: card 9001 (a fixture)", "", "Cards: 9001", ""]
    if date is not None:
        lines.extend(["Date: " + date, ""])
    if heading is not None:
        lines.append(heading)
        lines.append("")
        lines.extend(section_lines)
        lines.append("")
    lines.extend(["## Re-rank and top-5 Ready", "", "Nothing here is a follow-up line.", ""])
    return "\n".join(lines)


class RetroFollowupsCheckTests(unittest.TestCase):
    def make_folder(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        return Path(temporary.name)

    def write_retro(self, folder, name, text):
        path = folder / name
        path.write_text(text, encoding="utf-8", newline="")
        return path

    def run_script(self, *arguments):
        self.assertTrue(SCRIPT.is_file(), "scripts/check-retro-followups.py does not exist yet")
        return subprocess.run(
            [sys.executable, str(SCRIPT), *arguments],
            text=True,
            capture_output=True,
            check=False,
        )

    def line_number_of(self, text, needle):
        for number, line in enumerate(text.split("\n"), start=1):
            if needle in line:
                return number
        self.fail("fixture has no line with " + needle)

    # Criterion 1: each follow-up line is a #id or a reasoned none

    def test_section_with_no_follow_up_lines_exits_1_naming_the_file_and_heading_line(self):
        # Given (criterion 1) a retro whose follow-ups section holds prose and no bullet line
        folder = self.make_folder()
        text = retro(["Every follow-up is a filed card (#id) or none: reason, but none are listed."])
        path = self.write_retro(folder, "card-9001-2026-11-27.md", text)

        # When the checker runs on that retro
        result = self.run_script(str(path))

        # Then it exits 1 naming the file and the heading line
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        heading_line = self.line_number_of(text, HEADING)
        self.assertIn(path.name + ":" + str(heading_line), result.stdout + result.stderr)

    def test_line_with_neither_an_id_nor_a_none_exits_1_naming_the_file_and_line(self):
        # Given (criterion 1) a retro with one good bullet and one bullet carrying neither a #id nor a none
        folder = self.make_folder()
        bad = "- the retry waits can lengthen a secondary limit and nobody filed it"
        text = retro(["- a filed follow-up: #514", bad])
        path = self.write_retro(folder, "card-9001-2026-11-27.md", text)

        # When the checker runs on that retro
        result = self.run_script(str(path))

        # Then it exits 1 naming the file and the line of the bad bullet, and not the good one
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        output = result.stdout + result.stderr
        bad_line = self.line_number_of(text, bad)
        good_line = self.line_number_of(text, "#514")
        self.assertIn(path.name + ":" + str(bad_line), output)
        self.assertNotIn(path.name + ":" + str(good_line) + ":", output)

    def test_bare_none_exits_1_naming_the_file_and_line(self):
        # Given (criterion 1) a retro whose only follow-up line ends in a bare none with no reason
        folder = self.make_folder()
        bare = "- the fake differs from real gh at the process boundary: none"
        text = retro([bare])
        path = self.write_retro(folder, "card-9001-2026-11-27.md", text)

        # When the checker runs on that retro
        result = self.run_script(str(path))

        # Then it exits 1 naming the file and the line of the bare none
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn(path.name + ":" + str(self.line_number_of(text, bare)), result.stdout + result.stderr)

    def test_none_with_a_reason_of_fewer_than_three_words_exits_1_naming_the_line(self):
        # Given (criterion 1, boundary) a follow-up line whose none: reason is two words
        folder = self.make_folder()
        short = "- an old limit: none: not needed"
        text = retro([short])
        path = self.write_retro(folder, "card-9001-2026-11-27.md", text)

        # When the checker runs on that retro
        result = self.run_script(str(path))

        # Then it exits 1 naming the file and the line
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn(path.name + ":" + str(self.line_number_of(text, short)), result.stdout + result.stderr)

    def test_retro_with_no_follow_ups_section_exits_1_naming_the_file(self):
        # Given (criterion 1, exception) a retro with no "Named limits and follow-ups" section
        folder = self.make_folder()
        path = self.write_retro(folder, "card-9001-2026-11-27.md", retro([], heading=None))

        # When the checker runs on that retro
        result = self.run_script(str(path))

        # Then it exits 1 naming the file
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn(path.name, result.stdout + result.stderr)

    def test_section_where_every_line_is_an_id_or_a_reasoned_none_exits_0(self):
        # Given (criterion 1) a retro whose bullets are a #id, a reasoned none, and both on one line
        folder = self.make_folder()
        text = retro(
            [
                "Every follow-up is a filed card (#id) or none: reason.",
                "",
                "- a gap in the fake: #514",
                "- an accepted title read: none: accepted at sign-off as harmless",
                "- a late limit: none: #515 already carries it in full",
            ]
        )
        path = self.write_retro(folder, "card-9001-2026-11-27.md", text)

        # When the checker runs on that retro
        result = self.run_script(str(path))

        # Then it exits 0
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)

    # Criterion 2: many retros, older ones left as written

    def make_root(self):
        root = self.make_folder()
        (root / "docs" / "retros").mkdir(parents=True)
        return root

    def test_with_no_argument_only_retros_dated_2026_11_27_or_later_are_checked(self):
        # Given (criterion 2) a folder with a failing retro dated 2026-11-26 and a passing one dated 2026-11-27
        root = self.make_root()
        retros = root / "docs" / "retros"
        old_bad = retro(["- prose with no id and no none"], date="2026-11-26")
        self.write_retro(retros, "card-9000-2026-11-26.md", old_bad)
        self.write_retro(retros, "card-9001-2026-11-27.md", retro(["- filed: #514"]))

        # When the checker runs with no argument over that root
        result = self.run_script("--root", str(root))

        # Then the older retro is left as written and the run exits 0
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)

    def test_with_no_argument_a_failing_new_retro_exits_1_naming_that_file_and_line(self):
        # Given (criterion 2) a failing retro dated 2026-11-27, a failing one dated 2026-11-26 and a passing newer one
        root = self.make_root()
        retros = root / "docs" / "retros"
        bad = "- prose with no id and no none"
        new_bad = retro([bad])
        self.write_retro(retros, "card-9000-2026-11-26.md", retro([bad], date="2026-11-26"))
        self.write_retro(retros, "card-9001-2026-11-27.md", new_bad)
        self.write_retro(retros, "card-9002-2026-11-28.md", retro(["- filed: #514"], date="2026-11-28"))

        # When the checker runs with no argument over that root
        result = self.run_script("--root", str(root))

        # Then it exits 1 naming the new failing file and its line, and not the older or the passing file
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        output = result.stdout + result.stderr
        self.assertIn("card-9001-2026-11-27.md:" + str(self.line_number_of(new_bad, bad)), output)
        self.assertNotIn("card-9000-2026-11-26.md", output)
        self.assertNotIn("card-9002-2026-11-28.md", output)

    def test_real_retros_folder_passes_with_no_argument(self):
        # Given (criterion 2) the real docs/retros folder as it stands, with card 201's and card 462's retros in it
        # When the checker runs with no argument
        result = self.run_script()

        # Then it exits 0
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)

    # Boundary tests, declared in slice Amendment 1: behaviour already correct, proven by the reverts they catch

    def check_one_bullet(self, bullet):
        folder = self.make_folder()
        text = retro([bullet])
        path = self.write_retro(folder, "card-9001-2026-11-27.md", text)
        return path, text, self.run_script(str(path))

    def test_bare_hash_without_digits_is_not_a_card_id_and_exits_1(self):
        # Given (criterion 1, #id shape; boundary test, declared in slice Amendment 1) a bullet with a "#" and no digits
        bullet = "- see the #id column"

        # When the checker runs on that retro
        path, text, result = self.check_one_bullet(bullet)

        # Then it exits 1 naming the file and the line
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn(path.name + ":" + str(self.line_number_of(text, bullet)), result.stdout + result.stderr)

    def test_bare_digits_without_a_hash_are_not_a_card_id_and_exit_1(self):
        # Given (criterion 1, #id shape; boundary test, declared in slice Amendment 1) a bullet with digits and no "#"
        bullet = "- card 514"

        # When the checker runs on that retro
        path, text, result = self.check_one_bullet(bullet)

        # Then it exits 1 naming the file and the line
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn(path.name + ":" + str(self.line_number_of(text, bullet)), result.stdout + result.stderr)

    def test_none_with_a_reason_of_exactly_three_words_exits_0(self):
        # Given (criterion 1, three-word minimum, passing side; boundary test, declared in slice Amendment 1) a none: reason of three words
        bullet = "- an old limit: none: not needed today"

        # When the checker runs on that retro
        path, text, result = self.check_one_bullet(bullet)

        # Then it exits 0
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)

    def scan_one_retro(self, name, text):
        root = self.make_root()
        self.write_retro(root / "docs" / "retros", name, text)
        return self.run_script("--root", str(root))

    def test_date_line_wins_over_a_disagreeing_file_name_when_it_is_new(self):
        # Given (criterion 2, date source; boundary test, declared in slice Amendment 1) a failing retro named for 2026-11-01 with Date: 2026-11-28
        text = retro(["- prose with no id and no none"], date="2026-11-28")

        # When the checker runs with no argument
        result = self.scan_one_retro("card-9003-2026-11-01.md", text)

        # Then the Date: line wins, the retro is checked, and the run exits 1 naming it
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn("card-9003-2026-11-01.md", result.stdout + result.stderr)

    def test_date_line_wins_over_a_disagreeing_file_name_when_it_is_old(self):
        # Given (criterion 2, date source; boundary test, declared in slice Amendment 1) a failing retro named for 2026-11-28 with Date: 2026-11-01
        text = retro(["- prose with no id and no none"], date="2026-11-01")

        # When the checker runs with no argument
        result = self.scan_one_retro("card-9004-2026-11-28.md", text)

        # Then the Date: line wins, the retro is left as written, and the run exits 0
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)

    def test_retro_with_only_a_date_line_is_checked(self):
        # Given (criterion 2, date source; boundary test, declared in slice Amendment 1) a failing retro with a Date: line and no date in its name
        text = retro(["- prose with no id and no none"], date="2026-11-28")

        # When the checker runs with no argument
        result = self.scan_one_retro("notes-on-a-card.md", text)

        # Then it is checked and the run exits 1 naming it
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn("notes-on-a-card.md", result.stdout + result.stderr)

    def test_retro_with_only_a_dated_file_name_is_checked(self):
        # Given (criterion 2, date source; boundary test, declared in slice Amendment 1) a failing retro with no Date: line and a dated name
        text = retro(["- prose with no id and no none"], date=None)

        # When the checker runs with no argument
        result = self.scan_one_retro("card-9005-2026-11-28.md", text)

        # Then it is checked and the run exits 1 naming it
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn("card-9005-2026-11-28.md", result.stdout + result.stderr)

    def test_two_failing_files_with_three_findings_are_all_reported(self):
        # Given (criterion 2, every failing file and line; boundary test, declared in slice Amendment 1) two failing retros, one with two bad bullets
        root = self.make_root()
        retros = root / "docs" / "retros"
        first = retro(["- first bad bullet", "- second bad bullet"])
        second = retro(["- third bad bullet"], date="2026-11-28")
        self.write_retro(retros, "card-9001-2026-11-27.md", first)
        self.write_retro(retros, "card-9002-2026-11-28.md", second)

        # When the checker runs with no argument over that root
        result = self.run_script("--root", str(root))

        # Then it exits 1 and names all three findings
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        output = result.stdout + result.stderr
        self.assertIn("card-9001-2026-11-27.md:" + str(self.line_number_of(first, "first bad")), output)
        self.assertIn("card-9001-2026-11-27.md:" + str(self.line_number_of(first, "second bad")), output)
        self.assertIn("card-9002-2026-11-28.md:" + str(self.line_number_of(second, "third bad")), output)

    # Criterion 3: the checklist names the check

    def test_done_retro_checklist_holds_the_follow_up_line_with_the_script_as_evidence_not_gate(self):
        # Given (criterion 3) checklists/done-retro.md
        lines = CHECKLIST.read_text(encoding="utf-8").splitlines()

        # When a guard test looks for the line that names the script
        named = [line for line in lines if SCRIPT_NAME in line]

        # Then exactly one line names it, says #id and none: <reason>, and gives it as Evidence: and not Gate:
        self.assertEqual(1, len(named), "checklists/done-retro.md must name " + SCRIPT_NAME + " on one line")
        line = named[0]
        self.assertIn("#id", line)
        self.assertIn("none: <reason>", line)
        self.assertIn("Evidence:", line)
        self.assertNotIn("Gate:", line)
        self.assertLess(line.index("Evidence:"), line.index(SCRIPT_NAME))


if __name__ == "__main__":
    unittest.main()
