## Red (ctx-463r)

Seat: claude sonnet (claude-sonnet-5-5), fresh, test author, worktree ~/projects/wt-463, branch card-463. Times below are as read from `date -u` when read.

Before-red caller runs (D304), started 2026-11-28 07:42:10Z (read from date -u):
- `python -m unittest tests.test_mob_process`: Ran 86 tests in 125.217s, OK.
- `python ~/mob-crosscli/loop_checklists.py --help`: read; usage is `python loop_checklists.py <checklists folder>`.
- `python ~/mob-crosscli/loop_checklists.py ~/projects/wt-463/checklists` (read from date -u 07:44:16Z): exit 1 with five problems, all in decider.md and all present before this card: (1) item naming `scripts/check-decisions-index.py` is not a gate script; (2) ruling item 'voters are the declared roles' lost mob_process.py record; (3) '<role> (<model>): vote' lost mob_process.py record; (4) 'probe evidence' lost mob_process.py record; (5) 'tally groups by role' missing as its own item. done-retro.md raised no problem.

New file: tests/test_retro_followups_463.py (10 tests, LF endings, fixtures in temporary folders; only test_real_retros_folder_passes_with_no_argument reads the real docs/retros). Every test has a Given/When/Then comment naming its criterion. No test passed today; no characterisation test.

Failures (read 07:44:46Z): all 10 FAIL by assertion. Nine fail on `AssertionError: False is not true : scripts/check-retro-followups.py does not exist yet` (the helper asserts the script exists before running it):
- test_section_with_no_follow_up_lines_exits_1_naming_the_file_and_heading_line (criterion 1)
- test_line_with_neither_an_id_nor_a_none_exits_1_naming_the_file_and_line (criterion 1)
- test_bare_none_exits_1_naming_the_file_and_line (criterion 1)
- test_none_with_a_reason_of_fewer_than_three_words_exits_1_naming_the_line (criterion 1)
- test_retro_with_no_follow_ups_section_exits_1_naming_the_file (criterion 1)
- test_section_where_every_line_is_an_id_or_a_reasoned_none_exits_0 (criterion 1)
- test_with_no_argument_only_retros_dated_2026_11_27_or_later_are_checked (criterion 2)
- test_with_no_argument_a_failing_new_retro_exits_1_naming_that_file_and_line (criterion 2)
- test_real_retros_folder_passes_with_no_argument (criterion 2)
The tenth: test_done_retro_checklist_holds_the_follow_up_line_with_the_script_as_evidence_not_gate (criterion 3) fails on `AssertionError: 1 != 0 : checklists/done-retro.md must name scripts/check-retro-followups.py on one line`.

Summary line: `Ran 10 tests in 0.045s` / `FAILED (failures=10)`.

After-red rerun of `python -m unittest tests.test_mob_process` (finished 07:46:49Z, read from date -u): Ran 86 tests in 118.861s, OK.

Interface the tests assume (from architect.md): args are retro paths; `--root <dir>` with docs/retros/*.md and no path scans retros dated >= 2026-11-27 (Date: line wins, else the filename date); findings print as `<file>:<line>: ...` on stdout or stderr; the heading line is named for an empty section.
