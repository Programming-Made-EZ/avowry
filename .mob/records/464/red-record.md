# Card 464 red record (test author, claude-sonnet-5-5, ctx-464r, fresh)

Commit: ebb0d3b8978ef48ee0cb2a679ba2608d978c2f0f on card-464 (only tests/test_retro_pushed_464.py; local, not pushed). 18 tests.

## Baselines (before any test was written; times from date -u)

- 2026-11-28T14:26:27Z to 14:28:14Z: `python -m unittest tests.test_retro_followups_463 tests.test_retro_pick_466 tests.test_mob_process`: Ran 126 tests, OK.
- 2026-11-28T14:28:14Z: `python ~/mob-crosscli/loop_checklists.py ~/projects/wt-464/checklists`: exit 1 with the 5 older decider.md problems (same as the baseline since card 463); none about done-retro.md.
- New tests run at 2026-11-28T14:29:37Z: Ran 18, FAILED (failures=18), no errors.

## D310 (b): boundaries and the test covering each

| Boundary (design / Note 1 / card) | Test |
|---|---|
| not pushed: exit 1, not-reachable line naming retro and commit (seed pushed, retro committed after) | test_unpushed_retro_exits_1_naming_the_retro_and_its_commit |
| pushed: exit 0, pushed line on stdout, empty stderr | test_pushed_retro_exits_0_with_the_pushed_line_on_stdout |
| mixed list: any failure gives exit 1, each retro reported | test_one_unpushed_retro_among_pushed_ones_exits_1_and_reports_each |
| edit committed after the push | test_retro_edited_and_committed_after_the_push_exits_1 |
| cannot tell: no origin remote (commit known) | test_no_origin_remote_exits_1_cannot_tell |
| cannot tell: no refs/remotes/origin/main (commit known) | test_origin_without_refs_remotes_origin_main_exits_1_cannot_tell |
| cannot tell: retro has no commit yet (commit "-") | test_retro_with_no_commit_yet_exits_1_cannot_tell_with_a_dash_commit |
| cannot tell: path outside repository (commit "-") | test_path_outside_the_repository_exits_1_cannot_tell |
| cannot tell: git executable not found (commit "-"; PATH holds an empty dir) | test_git_executable_missing_exits_1_cannot_tell |
| no --root: root defaults to the script's own repository | test_default_root_is_the_scripts_own_repository_so_a_temporary_path_is_outside_it |
| --root DIR | every other test passes --root |
| cutoff: 2026-11-27 is checked | test_no_argument_checks_a_retro_dated_2026_11_27_and_exits_1_when_it_is_unpushed |
| cutoff: 2026-11-26 is skipped (exit 0, not named) | test_no_argument_skips_a_retro_dated_2026_11_26 |
| cutoff: both present, only 27th named | test_no_argument_checks_only_the_cutoff_retro_when_old_and_new_are_both_unpushed |
| path argument checked whatever its date | test_a_path_argument_is_checked_whatever_its_date |
| no fetch / ls-remote / gh: source | test_script_source_runs_no_fetch_ls_remote_or_gh (uses `\bgh\b`, so prose such as "through " does not trip it) |
| no fetch / ls-remote: runtime (GIT_TRACE) | test_git_commands_run_by_the_checker_include_no_fetch_or_ls_remote |
| checklist line, exact, sole line naming the script as Evidence | test_done_retro_checklist_holds_the_design_line_naming_the_script_as_evidence |
| existing checklist lines unchanged, new line last | test_done_retro_checklist_keeps_every_existing_line_unchanged |

Assumptions the green must meet (from Note 1 and the design): `<file>` is the path as given on the command line (or `<root>/docs/retros/<name>` in no-argument mode, as followups.default_retros returns it); the commit is shown for no origin remote and no remote ref (Note 1 lists the "-" cases as only: no commit yet, git missing, path outside); the pushed line goes to stdout, the other lines to stderr. The design says the new checklist line is appended at the end; the existing file has 19 lines, and the test pins those 19 as they stand.

## Safety

Every git call in the test file is `git -C <path>` with the path asserted inside the TemporaryDirectory (inside_tmp, raising otherwise); the only push is push_main, which first asserts the repository is inside the temporary directory and that `git remote get-url origin` is an absolute local path (no "://" or "@") inside it. No network, no gh. GIT_CONFIG_GLOBAL is the null device and GIT_CONFIG_NOSYSTEM is set for the fixture git calls.

## Each test and its failure reason at the red (all 18 fail, none pass)

- 16 tests: "AssertionError: False is not true : scripts/check-retro-pushed.py does not exist yet" (the script does not exist). These are: the three push/unpushed tests (unpushed, pushed, mixed), the source scan, the GIT_TRACE test, the edited-after-push test, no origin, no remote ref, no commit yet, path outside, default root, git missing, and the four date/argument tests (27th checked, 26th skipped, only-the-27th, path argument).
- test_done_retro_checklist_holds_the_design_line_naming_the_script_as_evidence: "1 != 0 : the design's checklist line is missing".
- test_done_retro_checklist_keeps_every_existing_line_unchanged: the existing lines match, but the last line is still the card-463 line, not the new one (the new line is missing).

Fixtures did run before the script check in the failing tests only where the script check came later; the fixture code (init, bare origin, push) was exercised in all tests that set up a repository before calling run_script, and none raised a RuntimeError.

Next: the green, started by the facilitator seating the developer after the coach's verdict (D308, AC-099).

## Boundary tests (ctx-464r2)

Test author: claude sonnet, claude-sonnet-5-5, ctx-464r2, fresh. Added B1, B2 and B3 to tests/test_retro_pushed_464.py (the only file changed), as declared in slice Amendment 1. They pass on arrival, by design. Each mutation was applied to a scratch copy of the worktree in the system temp folder (never in the worktree) and `python -m unittest tests.test_retro_pushed_464` was run on the copy; times are `date -u` when each run finished.

| B id | mutation | result | time (date -u) |
|---|---|---|---|
| B1 | M10 (unknown merge-base code counts as pushed) | fails: test_b1_a_ref_git_cannot_compare_with_exits_1_cannot_tell_with_the_commit (only B1) | 2026-11-28T14:58:46Z |
| B1 | M11 (unknown code counts as not pushed) | fails: B1 only | 2026-11-28T14:59:20Z |
| B1 | M12 (`!= 1` counts as pushed) | fails: B1 only | 2026-11-28T14:59:55Z |
| B1 | M18 (sixth reason text) | fails: B1 only | 2026-11-28T15:00:30Z |
| B1 | M30 (dash instead of the commit) | fails: B1 only | 2026-11-28T15:01:05Z |
| B2 | M50 (date from the file name only) | fails: test_b2_the_date_line_wins_over_the_file_name_and_an_undated_retro_is_skipped (only B2) | 2026-11-28T15:01:40Z |
| B2 | M51 (an undated retro checked) | fails: B2 only | 2026-11-28T15:02:15Z |
| B2 | M62 (own default_retros by file-name date) | fails: B2 only | 2026-11-28T15:02:50Z |
| B3 | M56 (`parents[2]`) | fails: test_b3_the_root_default_is_the_folder_above_the_scripts_folder (only B3) | 2026-11-28T15:03:24Z |
| B3 | M57 (`parents[0]`) | fails: B3 only | 2026-11-28T15:03:59Z |

Every B test fails on every mutation named for it.

Runs:
- Unmutated worktree, `python -m unittest tests.test_retro_pushed_464`: Ran 21 tests, OK (18 + 3), 2026-11-28T15:04:03Z to 2026-11-28T15:04:37Z.

Commit: 481664a on card-464 (local only, no push).

Next: the refactor, started by the facilitator seating the developer after the coach's verdict (D308, AC-099).
