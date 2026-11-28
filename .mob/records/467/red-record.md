# Card 467 red record (test author, claude-sonnet-5-5, ctx-467r, fresh; written 2026-11-28T17:52Z from date -u)

Worktree ~/projects/wt-467, branch card-467. One file committed: tests/test_rerank_note_467.py, 32 tests (30 in RerankNoteCheckTests, 2 in RunbookGuardTests). Commit sha: a7d8c9790b604d22c7b05f50b62377b006727af0 (local only; no push, no network). Every git call in the tests is `git -C <path>` inside a tempfile.TemporaryDirectory; the fixture refuses any path outside it. Fixed author and committer (Mob, mob@example.com), fixed dates, `git init -b main`, GIT_CONFIG_GLOBAL and GIT_CONFIG_NOSYSTEM off.

## Baselines (before any test was written; times from date -u)

- `python -m unittest tests.test_mob_process tests.test_retro_pushed_464`: started 2026-11-28T17:43:44Z, finished by 17:46:43Z: Ran 107 tests in 178.798s, OK.
- `python ~/mob-crosscli/loop_checklists.py ~/projects/wt-467/checklists`: 2026-11-28T17:46:48Z: exit 1, 5 problems, all in decider.md (the check-decisions-index.py gate-script item, and the four template-ruling items: voters are the declared roles, `<role> (<model>)` vote, probe evidence, tally groups by role). Matches the expected baseline (exit 1, 5 older decider.md problems).

## D304: tests reading docs/mob/STARTUP.md

Searched tests/ and scripts/ (grep -rIl for STARTUP.md and mob/STARTUP, also hooks/, and ~/mob-crosscli earlier): no test and no script reads docs/mob/STARTUP.md. The coach's finding is confirmed: none exists. The new RunbookGuardTests are the first guard of that file.

## Contract table map (design section 3 and section 4, Note 1) to tests

T = test in tests/test_rerank_note_467.py (RerankNoteCheckTests unless marked R = RunbookGuardTests).

rev-parse --show-toplevel
- exit 0, proceed: every happy-path test.
- 128, `<repo>: not a git repository` (stderr, exit 1, path as given): test_directory_that_is_not_a_git_repository_exits_1 (GIT_CEILING_DIRECTORIES set to the temp folder).
- git missing, `git executable not found` (Note 1): test_missing_git_executable_exits_1 (PATH set to an empty folder).
- any other nonzero, `<repo>: cannot run git` (Note 1): UNTESTED, BY CHOICE. No real git yields a non-128 failure from rev-parse in a temporary repository without a fake git executable, and a fake `git` cannot be placed first on PATH portably on Windows (CreateProcess does not run .cmd or script shims). The green record must name it as a branch beyond what is exercised.

log -n 1 --format=%H -- <retro>
- SHA returned: all retro tests.
- empty stdout (retro has no commit, excluded): test_uncommitted_retro_is_not_a_candidate, test_only_an_uncommitted_retro_counts_as_no_retro.
- 128 or other, `<retro>: cannot read commit log`: UNTESTED, BY CHOICE (same reason: cannot be provoked in a real repository without a fake git).

status --porcelain -- <note>
- `??` untracked: test_untracked_note_exits_1_not_committed, test_uncommitted_note_fails_even_when_a_committed_note_passes.
- `A ` added not committed: test_added_but_uncommitted_note_exits_1_not_committed (the fixture asserts the status starts with `A `).
- clean or tracked: every committed-note test.
- tracked with edits (` M`, Note 1: counts by its last commit): test_tracked_note_with_uncommitted_edits_counts_by_its_last_commit (exit 0) and test_tracked_older_note_edited_in_the_working_tree_is_still_older (exit 1 older).
- 128 or other, `<note>: cannot check status`: UNTESTED, BY CHOICE (same reason).

log -n 1 --format=%H -- <note>
- SHA returned: all committed-note tests.
- empty stdout with clean status (`<note>: not committed`): test_ignored_note_with_no_commit_exits_1_not_committed (a committed .gitignore hides the note, so status prints nothing and the log is empty).
- 128 or other, `<note>: cannot read commit log`: UNTESTED, BY CHOICE.

merge-base --is-ancestor <C_retro> <C_note>
- same commit (C_note == C_retro, exit 0, `<note>: committed in or after <retro>`): test_note_committed_in_the_same_commit_as_the_retro_exits_0, test_note_in_the_same_commit_as_the_newest_retro_passes_with_an_older_retro.
- 0 descendant: test_note_committed_in_a_later_commit_exits_0 and others.
- 1, `<note>: older than the retro (<retro>)`: test_note_committed_before_the_retro_is_older_even_with_a_later_clock_and_file_time, test_note_between_two_retros_is_older_than_the_newer_retro, test_a_retro_edited_in_a_later_commit_becomes_the_newest, test_tied_retros_with_an_older_note_name_the_first_path, test_tracked_older_note_edited_in_the_working_tree_is_still_older.
- 128 or other, `<note>: cannot determine ancestry against <retro>`: UNTESTED, BY CHOICE.

merge-base among retro candidates (latest-in-history search)
- 0 (candidate is a descendant, becomes the leader): test_newest_retro_by_history_is_chosen_not_by_name (B first, A second: A is chosen though its name sorts first), test_note_after_the_newest_retro_passes_with_several_retros.
- 1 (leader stays): test_note_between_two_retros_is_older_than_the_newer_retro, test_a_retro_edited_in_a_later_commit_becomes_the_newest (A leads, then B must not replace it since B is older).
- same commit tie, lexicographic path (design section 1): test_retros_in_one_commit_tie_and_the_first_path_in_order_is_named, test_tied_retros_with_a_note_in_a_later_commit_exit_0_naming_the_first_path, test_tied_retros_with_an_older_note_name_the_first_path (retros are committed with the later name listed first, so insertion order cannot satisfy them).
- 128 or other, `<retro>: cannot determine ancestry`: UNTESTED, BY CHOICE.

Output lines (section 4)
- note found: exit 0, stdout `<note>: committed in or after <retro>`, stderr empty: asserted by assert_passes_with in every passing test.
- no note, `<retro>: no re-rank note found under .mob/records/rerank/`: test_no_note_exits_1_naming_the_retro and the retro-order tests.
- older, not committed, no retro (`docs/retros: no retro found`), not a git repository: see above; every failing run asserts stdout is empty and stderr is exactly the one line.
- path form (relative to the repo root, forward slashes): test_paths_in_lines_are_relative_to_the_repo_root_with_forward_slashes (run from another directory with an absolute --repo) and every line assertion; default `--repo .` behaviour: test_default_repo_is_the_current_directory.
- the check only reads: test_the_check_does_not_change_the_repository (HEAD and status unchanged).

## Boundaries the card names, to tests

- no note: test_no_note_exits_1_naming_the_retro.
- a note in the same commit as the retro: test_note_committed_in_the_same_commit_as_the_retro_exits_0.
- a later note: test_note_committed_in_a_later_commit_exits_0.
- an older note (clock and file time later than the retro's): test_note_committed_before_the_retro_is_older_even_with_a_later_clock_and_file_time; the converse (early clock, committed after): test_note_with_an_earlier_clock_but_committed_after_the_retro_exits_0.
- an uncommitted untracked note: test_untracked_note_exits_1_not_committed (also the ignored-file variant).
- an added-but-uncommitted note: test_added_but_uncommitted_note_exits_1_not_committed.
- a tracked note with uncommitted edits counts by its last commit: the two tests under status above; also test_note_edited_and_recommitted_after_the_retro_exits_0.
- several retros committed in different orders, newest by history: test_newest_retro_by_history_is_chosen_not_by_name, test_note_between_two_retros_is_older_than_the_newer_retro, test_note_after_the_newest_retro_passes_with_several_retros, test_a_retro_edited_in_a_later_commit_becomes_the_newest.
- ties: the three tied-retro tests.
- no retro: test_no_retro_at_all_exits_1, test_only_an_uncommitted_retro_counts_as_no_retro, test_empty_repository_exits_1_with_the_no_retro_line.
- not a git repository: test_directory_that_is_not_a_git_repository_exits_1 (and git missing: test_missing_git_executable_exits_1).
- one older and one newer note: test_one_older_and_one_newer_note_exits_0_naming_the_newer; an uncommitted note beside a passing committed note exits 1 (criterion 2): test_uncommitted_note_fails_even_when_a_committed_note_passes.
- runbook (criterion 3): RunbookGuardTests.test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet (exact Note 1 bullet at line 29, directly after the first bullet of section 5 at line 28, once in the file) and test_every_other_runbook_line_is_unchanged (the SHA-256 of each of the 52 current lines plus the final empty entry is pinned; with the bullet removed the file must equal them in order).

## Failure reasons (run 2026-11-28T17:50:40Z, all 32 FAIL, none pass)

- 30 script tests: `python scripts/check-rerank-note.py` does not exist (python exits 2, "can't open file"), so each exit-code assertion fails (2 != 0, or 2 != 1).
- test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet: line 29 is the task-force bullet, not the check bullet (the bullet is missing).
- test_every_other_runbook_line_is_unchanged: 53 != 54 (the file has 53 line entries and the bullet would make 54; the other 52 lines match the pins, so the pin set is correct).
- Two fixture slips found and fixed before the commit: git() stripped leading spaces so an " M" status check misread (now rstrip of the newline only), and test_the_check_does_not_change_the_repository first passed before the green because it asserted nothing about the run; it now asserts the not-committed line and fails for the missing script. No test passes before the green, and no characterisation test exists.
- The new run takes about 31 s (32 tests, each building a temporary repository).

## Notes

- The shell was used once to patch one line of the test file (a rstrip fix) before the Edit tool took over; the file was otherwise written with the file tool, and the corrected state was the one committed. The committed file is the final state.
- The pre-commit hook printed the board archive lines and "decision index: 304 records across 5 areas, passed"; the commit contains only tests/test_rerank_note_467.py.
- The tests expect the exact lines of Note 1 and design section 4; the green names any branch beyond them.

Next: the green, started by the facilitator seating the developer after the coach's verdict (D308, AC-099).

## Boundary tests (ctx-467r2)

Test author: claude sonnet, claude-sonnet-5-5, ctx-467r2, fresh. B1 to B6 added to tests/test_rerank_note_467.py only, as declared in slice Amendment 1 and given in review.md (each with a Given/When/Then comment naming its B id and mutation ids). Every git call in the tests is `git -C <path>` inside the test's temporary directory; B3 overwrites only the temporary repository's .git/index, B4 and B5 remove only a loose tree object of the temporary repository. They passed on arrival, by design (Amendment 1).

Revert table: each mutation applied to a scratch copy of scripts/check-rerank-note.py in a temp folder outside the worktree (one fresh copy per mutation, with the tests and STARTUP.md), then the B tests run against the copy (`python -m unittest tests.test_rerank_note_467 -k test_b`, 6 tests; the unmutated copy: 6 ran, none failed). Run 2026-11-28T18:28:26Z to 18:29:09Z.

| B id | mutation | result |
|---|---|---|
| B1 | Q17 (`??` test removed) | failed: test_b1 |
| B1 | Q19 (both prefix tests removed) | failed: test_b1, test_b2 |
| B2 | Q18 (`A ` test removed) | failed: test_b2 |
| B2 | Q19 | failed: test_b1, test_b2 |
| B3 | Q15 (status raise removed) | failed: test_b3 |
| B3 | Q16 (`cannot check status` text changed) | failed: test_b3 |
| B4 | Q06 (`cannot read commit log` text changed) | failed: test_b4, test_b5 |
| B4 | Q07 (log raise removed) | failed: test_b4, test_b5 |
| B5 | Q06 | failed: test_b4, test_b5 |
| B5 | Q07 | failed: test_b4, test_b5 |
| B6 | Q47 (leader chosen by committer time) | failed: test_b6 |

Every B test failed on every mutation named for it. No other B test failed on a mutation not named for it, except B4 and B5 sharing Q06 and Q07 and B1 and B2 sharing Q19, as expected.

Runs with times (from `date -u`):
- `python -m unittest tests.test_rerank_note_467`: 2026-11-28T18:27:14Z to 18:28:11Z, Ran 38 tests, OK.
- Mutation runs: 2026-11-28T18:28:26Z to 18:29:09Z (table above).

Commit: 376813a on card-467 (only tests/test_rerank_note_467.py, +107 lines), local only, no push. `git -C ~/projects/wt-467 status --short` empty after the commit.

Next: the refactor, started by the facilitator seating the developer after the coach's verdict (D308, AC-099).

## Runbook guard narrowed (ctx-467r3)

Test author claude-sonnet-5-5, ctx-467r3, fresh, 2026-11-28 (times from date -u). Worktree ~/projects/wt-467, branch card-467, HEAD d04b357 before the change. Only tests/test_rerank_note_467.py changed (edit tool; no shell file writes). test_every_other_runbook_line_is_unchanged is now test_every_other_line_of_runbook_section_5_is_unchanged: it takes the lines from "## 5. The loop" up to "## 6. Escalation", removes Note 1's bullet, and requires the rest to equal the pinned hashes of section 5 (the pinned slice is found by the hashes of the two headings); it also requires the bullet to be present in section 5. Lines outside section 5 are not pinned. The Given/When/Then comment was rewritten to say so. Every other test is unchanged.

Four checks, each on scratch copies of the test file and STARTUP.md in a temp folder (run as RunbookGuardTests; the worktree was never touched; the temp folder was removed after):
- (a) Note 1's bullet removed: both runbook tests FAIL (the section 5 test and the bullet-after-first-bullet test).
- (b) another line of section 5 changed (the task force bullet): test_every_other_line_of_runbook_section_5_is_unchanged FAILS.
- (c) the bullet moved below the second bullet: test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet FAILS.
- (d) a line added to section 7: neither runbook test fails (2 tests OK).

Run on the worktree: `python -m unittest tests.test_rerank_note_467`, 2026-11-28T19:23:18Z to 19:24:11Z: Ran 38 tests in 52.113s, OK.

Commit: 35ae9a1 on card-467 (only tests/test_rerank_note_467.py), local only, no push, no Co-Authored-By trailer. `git -C ~/projects/wt-467 status --short` empty after the commit.


Facilitator note (2026-11-28T19:25:10Z from date -u): this change to the test file came after the product manager's sign-off (on 05938a4); it narrows only the runbook guard to the card's scope (section 5), the criteria and their other tests are unchanged, and the sign-off's criterion-to-test map still holds (criterion 3's guard test is the renamed one).

Next: the gate on the merged tip, started by the facilitator after the coach's verdict (D296).

## Position test fixed (ctx-467r4)

Test author claude-sonnet-5-5, ctx-467r4, fresh, 2026-11-28 (times from date -u). Worktree ~/projects/wt-467, branch card-467, HEAD 35ae9a1 before the change. Only tests/test_rerank_note_467.py changed, with the edit tool. In test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet the absolute FIRST_BULLET_OF_SECTION_5_INDEX = 27 is replaced by FIRST_BULLET_OF_SECTION_5_OFFSET = 2: the first bullet must sit 2 lines below the "## 5. The loop" heading (the heading, a blank line, then the bullet), and the check bullet must follow it directly and appear once in the file. The Given/When/Then comment says so. Every other test is unchanged.

Checks on a scratch copy of STARTUP.md in a temp folder (the committed test file loaded in place with RUNBOOK pointed at the copy, RunbookGuardTests only; the worktree STARTUP.md was never touched; the copy was written with the file tool, mutated and undone with the edit tool, and the temp folder was removed after). Times UTC on 2026-11-28:
- R15 (a line added at the end of section 4), 19:57:23: both runbook tests pass (2 OK).
- R18 (the "An expired login" line of section 1 deleted), 19:57:29: both runbook tests pass (2 OK).
- R03 (check bullet moved below the task-force bullet), 19:57:40: fails 1, the position test, as recorded.
- R12 (a second copy of the bullet added at the end of section 5), 19:57:51: fails 2, both runbook tests, as recorded.
- R17 (bullet moved from section 5 to the end of section 7), 19:58:01: fails 2, both runbook tests, as recorded.
- R11 (first bullet and task-force bullet swapped, check bullet left second), 19:58:12: fails 1, test_every_other_line_of_runbook_section_5_is_unchanged (the position test passes), as recorded.
The baseline copy (cmp-identical to the worktree file) passed both tests before the mutations.

Run on the worktree: `python -m unittest tests.test_rerank_note_467`, 2026-11-28T19:58:16Z to 19:59:10Z: Ran 38 tests in 53.688s, OK.

Commit: c91e0f8 on card-467 (only tests/test_rerank_note_467.py), local only, no push, no Co-Authored-By trailer. `git -C ~/projects/wt-467 status --short` empty after the commit. No file was written through the shell except by the commit itself.

Next: QA's check of the position fix, then the product manager's notice, then the gate, started by the facilitator after the coach's verdict (D296).
