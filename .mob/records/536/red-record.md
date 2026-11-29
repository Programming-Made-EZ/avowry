# Card 536 red record (claude sonnet, claude-sonnet-5-5, ctx-536r, fresh; worktree ~/projects/wt-536, branch card-536)

Commit: 3883008 (local only, no push): tests/test_mob_process_536.py and tests/mob_process_536_baseline.txt.
All files were written with the file-writing and edit tools; no file was written through a shell string (the shell only ran tests and read-only git/python measurements whose output went to temp files outside the repository).

## Baselines (times from date -u)

- `python -m unittest tests.test_mob_process tests.test_mob_process_repeat_evidence`, 02:57:24Z to 02:59:25Z: Ran 90 tests in 120.2 s, OK.
- `python scripts/mob_process.py check` was NOT run as such: its `main` reads the issues through `gh` (network), which the task forbids. Instead the same `run_check` was timed with issues built from the records (one closed card per record, closedAt 2099) and the real git callable: 03:00:46Z to 03:20:23Z, 1177.2 s, exit 1, 130 `git log` calls for 65 records (two --follow calls per record), output the single line `::error::mob-process: MOB.md is not byte-identical to write-mob-md output` (MOB.md differs because the issues are synthetic). That output and exit code are the committed baseline (tests/mob_process_536_baseline.txt).

## D312 (a) contract map (design row -> test)

All tests are in tests/test_mob_process_536.py.
1. Batch log, exit 0, non-empty stdout -> RenameTests.test_renamed_record_keeps_first_commit_and_date; CallCountTests (both); WorktreeCharacterisationTests (all three).
2. Batch log, exit 0, empty stdout (no record ever committed) -> UncommittedAndShallowTests.test_staged_only_record_is_reported_as_unreadable_input, second half (only a staged record).
3. Batch log, exit != 0 / CalledProcessError / RuntimeError -> GitFailureTests.test_failing_batch_log_call_gives_exit_one_and_no_traceback (both exception types).
4. Batch log, staged but uncommitted record -> test_staged_only_record_is_reported_as_unreadable_input, first half (card 201 committed, 202 staged).
5. Batch log, shallow clone -> UncommittedAndShallowTests.test_shallow_clone_is_reported_as_today.
6. Fallback walk, exit 0 non-empty -> test_renamed_record_keeps_first_commit_and_date (the renamed record's first commit and date; own-commit finding and the closure-date finding in three closure settings).
7. Fallback walk, exit 0 empty stdout -> same as row 4 and row 2 (the staged record has no add commit in any walk).
8. Fallback walk, exit != 0 -> RenameTests.test_failing_follow_walk_for_a_renamed_record.
9. Any call, anything else (OSError) -> GitFailureTests.test_unexpected_os_error_from_git_is_reported_as_unreadable_input.
Criterion 1's measures: duration -> test_worktree_check_finishes_in_under_30_seconds; call count fixed -> CallCountTests (two) and test_worktree_log_calls_stay_at_a_fixed_number.

## D314 (c): attempts on branches the design calls unreachable or gets wrong

- Design row "shallow clone: no addition line is emitted for cards added before the graft": a real attempt in a temp repo (depth-1 clone, `git log --name-status -M --diff-filter=AR`) shows git DOES emit `A .mob/records/001.json` under the graft commit (the shallow root shows every file added). Today's `--follow` walk also returns the graft commit. So a shallow clone is today reported through the graft commit's date (here "record was first committed after issue closure"), not as missing; the test pins that.
- Design rows "staged-only / missing date -> reported downstream as 'record has no first-commit date', no traceback": FALSE for today's code. `record_dates[card]` is a KeyError that the check's `except (RuntimeError, IndexError, ValueError, CalledProcessError)` does not cover, so today's output is `::error::mob-process: check could not read its input: KeyError(202)` (exit 1, no traceback; check_records stops at that card). The tests pin today's behaviour (also for a failing batch log, KeyError of the first card, and a failing --follow walk). The "no first-commit date" message is reachable only when a date exists but is not a valid date (ValueError) or not at all in the loop; I did not provoke it. The green must keep KeyError(card) reporting (or the coach decides otherwise).
- Design row "batch exit != 0 -> `check could not read its input`" also differs from today (today: the same KeyError text for the first closed card). Pinned as today's.

## Tests (11; 4 failing for the predicted reasons, 7 characterisation passing); run 03:20:38Z to 03:39:43Z, 1144 s

1. WorktreeCharacterisationTests.test_worktree_check_output_and_exit_code_equal_the_baseline: ok (characterisation).
2. test_worktree_check_finishes_in_under_30_seconds: FAIL, 1111 s for 65 records (two --follow walks per record).
3. test_worktree_log_calls_stay_at_a_fixed_number: FAIL, 130 git log calls for 65 records.
4. CallCountTests.test_log_call_count_does_not_grow_with_the_number_of_records: FAIL, 4 != 16 (2 and 8 records).
5. CallCountTests.test_one_renamed_record_adds_one_log_call_not_one_per_record: FAIL, 8 != 20.
6. RenameTests.test_renamed_record_keeps_first_commit_and_date: ok (characterisation).
7. RenameTests.test_failing_follow_walk_for_a_renamed_record: ok (characterisation).
8. UncommittedAndShallowTests.test_staged_only_record_is_reported_as_unreadable_input: ok (characterisation).
9. UncommittedAndShallowTests.test_shallow_clone_is_reported_as_today: ok (characterisation).
10. GitFailureTests.test_failing_batch_log_call_gives_exit_one_and_no_traceback: ok (characterisation).
11. GitFailureTests.test_unexpected_os_error_from_git_is_reported_as_unreadable_input: ok (characterisation).

Notes for the green: the worktree tests take about 19 minutes until the batch pass exists. Tests 4 and 5 assert at most 2 log calls (one batch pass plus one --follow walk for a renamed record). Test 1 builds synthetic issues, so no gh is used.

Next: the green, started by the facilitator seating the developer after the coach's verdict (D308, AC-099).
