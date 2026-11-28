import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check-retro-pick.py"
CHECKLIST = ROOT / "checklists" / "done-retro.md"
SCRIPT_NAME = "scripts/check-retro-pick.py"
HEADING = "## Process improvement pick"
INDEX_TEXT = "\n".join(
    [
        "# Decision index",
        "",
        "## In force",
        "",
        "### process",
        "",
        "- [D296](process.md#d296) - a fixture decision",
        "- [D304](process.md#d304) - another fixture decision",
        "",
    ]
)


def retro(section_lines, heading=HEADING, date="2026-11-27"):
    """A fixture retro: a title, a Date line, then the pick section (or none when heading is None)."""
    lines = ["# Retro: card 9001 (a fixture)", "", "Cards: 9001", ""]
    if date is not None:
        lines.extend(["Date: " + date, ""])
    if heading is not None:
        lines.append(heading)
        lines.append("")
        lines.extend(section_lines)
        lines.append("")
    lines.extend(["## Re-rank and top-5 Ready", "", "Nothing here is a pick line.", ""])
    return "\n".join(lines)


class RetroPickCheckTests(unittest.TestCase):
    def make_root(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        (root / "docs" / "retros").mkdir(parents=True)
        (root / "docs" / "decisions").mkdir(parents=True)
        (root / "docs" / "decisions" / "INDEX.md").write_text(INDEX_TEXT, encoding="utf-8", newline="")
        return root

    def write_retro(self, root, name, text):
        path = root / "docs" / "retros" / name
        path.write_text(text, encoding="utf-8", newline="")
        return path

    def run_script(self, *arguments):
        self.assertTrue(SCRIPT.is_file(), "scripts/check-retro-pick.py does not exist yet")
        return subprocess.run(
            [sys.executable, str(SCRIPT), *arguments],
            text=True,
            capture_output=True,
            check=False,
        )

    def check_one(self, text, name="card-9001-2026-11-27.md"):
        root = self.make_root()
        path = self.write_retro(root, name, text)
        return path, self.run_script("--root", str(root))

    def line_number_of(self, text, needle):
        for number, line in enumerate(text.split("\n"), start=1):
            if needle in line:
                return number
        self.fail("fixture has no line with " + needle)

    def error_lines(self, result):
        return result.stderr.replace("\r\n", "\n").splitlines()

    # Criterion 1: a pick with a Decider and a counted tally

    def test_pick_with_decider_and_counted_tally_exits_0(self):
        # Given (criterion 1) a retro dated 2026-11-27 whose pick says "Decider D296 (3 of 3 counted Yes)"
        text = retro(["Run the slice first. Adopted as Decider D296 (3 of 3 counted Yes)."])

        # When the checker runs over it
        path, result = self.check_one(text)

        # Then it exits 0 and prints no error
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual("", result.stderr)

    def test_pick_with_no_d_number_exits_1_naming_the_missing_decider(self):
        # Given (criterion 1) a pick that has prose and a tally but no D number
        text = retro(["Run the slice first. Adopted as a Decider (3 of 3 counted Yes)."])
        heading_line = self.line_number_of(text, HEADING)

        # When the checker runs over it
        path, result = self.check_one(text)

        # Then it exits 1 with the design's line naming the missing Decider
        self.assertEqual(1, result.returncode)
        expected = "%s:%d: missing Decider D<digits> or reasoned 'none: <reason>'" % (path, heading_line)
        self.assertIn(expected, self.error_lines(result))

    def test_pick_with_a_d_number_and_no_tally_exits_1_naming_the_missing_tally(self):
        # Given (criterion 1) a pick that names D296 and no "<n> of <m>" tally
        text = retro(["Run the slice first. Adopted as Decider D296."])
        pick_line = self.line_number_of(text, "Adopted as Decider D296")

        # When the checker runs over it
        path, result = self.check_one(text)

        # Then it exits 1 with the design's line naming the missing tally for D296
        self.assertEqual(1, result.returncode)
        expected = "%s:%d: missing '<n> of <m>' tally for D296" % (path, pick_line)
        self.assertIn(expected, self.error_lines(result))

    def test_pick_with_tally_where_n_is_more_than_m_exits_1(self):
        # Given (criterion 1) a pick whose tally is "4 of 3" (n more than m)
        text = retro(["Run the slice first. Adopted as Decider D296 (4 of 3 counted Yes)."])
        pick_line = self.line_number_of(text, "Adopted as Decider D296")

        # When the checker runs over it
        path, result = self.check_one(text)

        # Then it exits 1 with the design's line: tally '4 of 3' must have n at most m
        self.assertEqual(1, result.returncode)
        expected = "%s:%d: tally '4 of 3' must have n at most m" % (path, pick_line)
        self.assertIn(expected, self.error_lines(result))

    def test_retro_with_no_pick_section_exits_1_naming_the_missing_section(self):
        # Given (criterion 1) a retro dated 2026-11-27 with no "Process improvement pick" section
        text = retro([], heading=None)

        # When the checker runs over it
        path, result = self.check_one(text)

        # Then it exits 1 with the design's line: <file>:1: missing '## Process improvement pick' section
        self.assertEqual(1, result.returncode)
        expected = "%s:1: missing '## Process improvement pick' section" % path
        self.assertIn(expected, self.error_lines(result))

    # Criterion 2: none, and a Decider that does not exist

    def test_reasoned_none_exits_0(self):
        # Given (criterion 2) a pick written as "none: <a reason of at least 3 words>"
        text = retro(["none: nothing in this card changed how the mob works."])

        # When the checker runs over it
        path, result = self.check_one(text)

        # Then it exits 0
        self.assertEqual(0, result.returncode, result.stderr)

    def test_bare_none_exits_1_saying_the_reason_needs_3_words(self):
        # Given (criterion 2) a pick that is a bare "none"
        text = retro(["none"])
        pick_line = self.line_number_of(text, "none")

        # When the checker runs over it
        path, result = self.check_one(text)

        # Then it exits 1 with the design's line: 'none' requires a reason of at least 3 words
        self.assertEqual(1, result.returncode)
        expected = "%s:%d: 'none' requires a reason of at least 3 words" % (path, pick_line)
        self.assertIn(expected, self.error_lines(result))

    def test_decider_missing_from_the_index_exits_1_naming_d999(self):
        # Given (criterion 2) a pick naming D999 with a valid tally, and an INDEX.md that has no D999
        text = retro(["Run the slice first. Adopted as Decider D999 (3 of 3 counted Yes)."])
        pick_line = self.line_number_of(text, "Adopted as Decider D999")

        # When the checker runs over it
        path, result = self.check_one(text)

        # Then it exits 1 with the design's line: Decider D999 not found in docs/decisions/INDEX.md
        self.assertEqual(1, result.returncode)
        expected = "%s:%d: Decider D999 not found in docs/decisions/INDEX.md" % (path, pick_line)
        self.assertIn(expected, self.error_lines(result))

    def test_adopting_decider_is_the_one_after_adopted_as_not_an_earlier_mention(self):
        # Given (criterion 2) a pick that mentions D999 first as background, then "Adopted as Decider D296 (3 of 3 ...)"
        text = retro(["Follows D999 in spirit. Adopted as Decider D296 (3 of 3 counted Yes)."])

        # When the checker runs over it
        path, result = self.check_one(text)

        # Then the adopting Decider is D296, which is in the index, so it exits 0
        self.assertEqual(0, result.returncode, result.stderr)

    # Boundary tests B1 to B9 (declared in slice Amendment 1, from the QA review; they pass on arrival)

    def test_b1_a_later_sections_decider_does_not_satisfy_the_pick_section(self):
        # B1 (criterion 1; kills M04, M05)
        # Given a retro dated 2026-11-27 whose pick section says only "Run the slice first." and whose
        # next section has "Decider D296 (3 of 3 counted Yes)"
        text = chr(10).join(
            [
                "# Retro: card 9001 (a fixture)",
                "",
                "Date: 2026-11-27",
                "",
                HEADING,
                "",
                "Run the slice first.",
                "",
                "## Named limits and follow-ups",
                "",
                "- Decider D296 (3 of 3 counted Yes) is cited here.",
                "",
            ]
        )
        heading_line = self.line_number_of(text, HEADING)

        # When the checker runs over its root
        path, result = self.check_one(text)

        # Then it exits 1 naming the missing Decider on the heading line
        self.assertEqual(1, result.returncode)
        expected = "%s:%d: missing Decider D<digits> or reasoned 'none: <reason>'" % (path, heading_line)
        self.assertIn(expected, self.error_lines(result))

    def test_b2_the_decider_after_adopted_as_wins_over_an_earlier_decider_mention(self):
        # B2 (criterion 2; kills M06, M07)
        # Given a pick "Follows Decider D999 in spirit. Adopted as Decider D296 (3 of 3 counted Yes)."
        text = retro(["Follows Decider D999 in spirit. Adopted as Decider D296 (3 of 3 counted Yes)."])

        # When the checker runs
        path, result = self.check_one(text)

        # Then it exits 0 (the adopting Decider is D296, not the earlier "Decider D999")
        self.assertEqual(0, result.returncode, result.stderr)

    def test_b3_decider_with_tally_and_no_adopted_as_passes_despite_an_earlier_bare_d_number(self):
        # B3 (criterion 1; kills M08, M10)
        # Given a pick "Expected outcome (D301). Decider D296 (3 of 3 counted Yes)." (no "adopted as";
        # the earlier D301 is not in the index)
        text = retro(["Expected outcome (D301). Decider D296 (3 of 3 counted Yes)."])

        # When the checker runs
        path, result = self.check_one(text)

        # Then it exits 0
        self.assertEqual(0, result.returncode, result.stderr)

    def test_b4_a_tally_of_9_of_10_is_n_at_most_m(self):
        # B4 (criterion 1, n at most m; kills M18)
        # Given a pick "Adopted as Decider D296 (9 of 10 counted Yes)."
        text = retro(["Adopted as Decider D296 (9 of 10 counted Yes)."])

        # When the checker runs
        path, result = self.check_one(text)

        # Then it exits 0 (the numbers are compared as numbers, not as text)
        self.assertEqual(0, result.returncode, result.stderr)

    def test_b5_a_two_word_none_reason_exits_1(self):
        # B5 (criterion 2; kills M19, M21)
        # Given a pick "none: too short" (a 2-word reason)
        text = retro(["none: too short"])
        pick_line = self.line_number_of(text, "none: too short")

        # When the checker runs
        path, result = self.check_one(text)

        # Then it exits 1 saying a 'none' reason needs at least 3 words
        self.assertEqual(1, result.returncode)
        expected = "%s:%d: 'none' requires a reason of at least 3 words" % (path, pick_line)
        self.assertIn(expected, self.error_lines(result))

    def test_b6_a_three_word_none_reason_exits_0(self):
        # B6 (criterion 2; kills M20)
        # Given a pick "none: no process change." (exactly 3 words)
        text = retro(["none: no process change."])

        # When the checker runs
        path, result = self.check_one(text)

        # Then it exits 0
        self.assertEqual(0, result.returncode, result.stderr)

    def test_b7_a_decider_that_is_only_a_prefix_of_an_index_entry_is_not_found(self):
        # B7 (criterion 2; kills M25, M26)
        # Given an INDEX.md listing D296 and D304 only and a pick "Adopted as Decider D29 (3 of 3 counted Yes)."
        text = retro(["Adopted as Decider D29 (3 of 3 counted Yes)."])
        pick_line = self.line_number_of(text, "Adopted as Decider D29")

        # When the checker runs
        path, result = self.check_one(text)

        # Then it exits 1 saying D29 is not found in the index
        self.assertEqual(1, result.returncode)
        expected = "%s:%d: Decider D29 not found in docs/decisions/INDEX.md" % (path, pick_line)
        self.assertIn(expected, self.error_lines(result))

    def test_b8_a_named_retro_file_is_checked_whatever_its_date(self):
        # B8 (criterion 1; kills M35)
        # Given a retro card-9000-2026-11-26.md, dated 2026-11-26, with no pick section
        root = self.make_root()
        path = self.write_retro(
            root, "card-9000-2026-11-26.md", retro([], heading=None, date="2026-11-26")
        )

        # When the checker runs with that file as its argument
        result = self.run_script("--root", str(root), str(path))

        # Then it exits 1 with "<file>:1: missing '## Process improvement pick' section"
        self.assertEqual(1, result.returncode)
        expected = "%s:1: missing '## Process improvement pick' section" % path
        self.assertIn(expected, self.error_lines(result))

    def test_b9_the_default_root_is_the_scripts_repository(self):
        # B9 (criterion 3; kills M39)
        # Given a temporary root holding copies of check-retro-pick.py and check-retro-followups.py, the
        # fixture INDEX.md, and docs/retros/card-9001-2026-11-27.md with no pick section
        root = self.make_root()
        (root / "scripts").mkdir()
        for name in ("check-retro-pick.py", "check-retro-followups.py"):
            (root / "scripts" / name).write_text(
                (ROOT / "scripts" / name).read_text(encoding="utf-8"), encoding="utf-8", newline=""
            )
        path = self.write_retro(root, "card-9001-2026-11-27.md", retro([], heading=None))

        # When the copied script runs with no argument and no --root
        result = subprocess.run(
            [sys.executable, str(root / "scripts" / "check-retro-pick.py")],
            text=True,
            capture_output=True,
            check=False,
        )

        # Then it exits 1 naming card-9001-2026-11-27.md:1 (the default root is the script's repository)
        self.assertEqual(1, result.returncode, result.stderr)
        self.assertIn("card-9001-2026-11-27.md:1: missing '## Process improvement pick' section", result.stderr)

    # Criterion 3: older retros, the real folder and the checklist line

    def test_retro_dated_before_the_cutoff_is_not_checked(self):
        # Given (criterion 3) a retro dated 2026-11-26 with no pick section at all
        text = retro([], heading=None, date="2026-11-26")

        # When the checker runs with no retro argument over that root
        path, result = self.check_one(text, name="card-9000-2026-11-26.md")

        # Then it exits 0 and says nothing about that file
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertNotIn("card-9000", result.stderr)

    def test_a_retro_dated_on_the_cutoff_is_checked(self):
        # Given (criterion 3) a retro dated 2026-11-27 with no pick section
        text = retro([], heading=None, date="2026-11-27")

        # When the checker runs over the root
        path, result = self.check_one(text)

        # Then it exits 1, so the cutoff day itself is inside the check
        self.assertEqual(1, result.returncode)
        self.assertIn(str(path), result.stderr)

    def test_the_real_retros_folder_exits_0_with_no_argument(self):
        # Given (criterion 3) the repository's real docs/retros/ and docs/decisions/INDEX.md
        # When the checker runs with no argument
        result = self.run_script()

        # Then it exits 0 (the card 462 and 463 retros carry their counted tallies)
        self.assertEqual(0, result.returncode, result.stderr)

    def test_done_retro_checklist_names_the_script_as_evidence_on_the_decider_pick_line(self):
        # Given (criterion 3) checklists/done-retro.md
        lines = CHECKLIST.read_text(encoding="utf-8").splitlines()

        # When a guard test looks for the line that names the script
        named = [line for line in lines if SCRIPT_NAME in line]

        # Then exactly one line names it: the "One Decider pick" line, with Evidence: before the script
        self.assertEqual(1, len(named), "checklists/done-retro.md must name " + SCRIPT_NAME + " on one line")
        line = named[0]
        self.assertTrue(line.startswith("- One Decider pick"), line)
        self.assertIn("Evidence: `" + SCRIPT_NAME + "`", line)
        self.assertLess(line.index("Evidence:"), line.index(SCRIPT_NAME))
        self.assertIn("Gate: `mob_process.py pushed-retros`", line)
        self.assertIn("Card: #23", line)


if __name__ == "__main__":
    unittest.main()
