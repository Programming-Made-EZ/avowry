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

## Second red (ctx-536r2)

Test author: claude sonnet, claude-sonnet-5-5, ctx-536r2, fresh (D320). Worktree ~/projects/wt-536, branch card-536. Commit: 7b2a786 (local only, no push), tests/test_mob_process_536.py only (18 tests added: 1 failing for the predicted reasons, 17 pinning today's output). scripts/mob_process.py (the first green's uncommitted change) stayed unstaged and untouched.
File-writing rule (AC-139): the test file and this section were written with the edit tool only. Shell use: read-only git and python runs, temp-folder repositories, and two `cp` commands that copied main's scripts/mob_process.py (from the main checkout, clean and identical to card-536's committed copy) and the test file and baseline into the scratch folder ~/AppData/Local/Temp/s536main (a temp folder). No file in the repository was written through a shell.
Times from date -u: scratch run of the new classes 04:37:06Z to 04:38:46Z (first run, two fixture mistakes of mine then fixed) and 04:39:03Z to 04:40:55Z (final file); whole file on the worktree 04:39:03Z to 04:44:37Z, Ran 29 tests in 333.6 s.

### Contract map (D312 (a)): every row of the addendum's table to a test

1. Ancestry map, exit 0, non-empty -> every fixture; EvidenceCallCountTests (rev-list at most 1).
2. Ancestry map, failure -> EvidenceGitFailureTests.test_failing_ancestry_map_is_reported_as_unreadable_input (RuntimeError and OSError: exit 1, no traceback, `check could not read its input: <repr>`).
3. Batch, commit entry -> test_valid_evidence_is_accepted_whatever_form_it_is_cited_in (full sha, 10-character abbreviation, HEAD~1), the date tests, the message test, test_commit_cited_by_two_cards_is_reported_as_reused_..., test_a_record_citing_its_own_commit_is_reported.
4. Batch, `<value> missing` -> test_missing_object_or_ref_is_not_a_reachable_matching_commit (a 40-hex sha that does not exist; a ref name that does not exist).
5. Batch, non-commit type -> test_blob_or_tree_cited_as_evidence_is_not_a_reachable_matching_commit (blob and tree subtests). Tag objects are not tested: the addendum treats a tag as "not a commit", but today an annotated tag or lightweight tag name is read through merge-base and show, so what today prints for a tag was not pinned (the coach may want it decided).
6. Batch, exit 0, empty stdout -> EvidenceCallCountTests.test_only_decision_evidence_makes_no_evidence_reads (all seats cite D anchors: no merge-base, rev-parse or show, at most one cat-file).
7. Batch, exit != 0 / any exception -> EvidenceGitFailureTests.test_failing_evidence_batch_is_contained (RuntimeError, CalledProcessError, OSError raised by cat-file: exit 1, no traceback, every line a check annotation). Vacuous on main and on the worktree (no cat-file call is made there); it binds the green.
8. "Any call, anything else" -> the OSError cases of rows 2 and 7.
Extra behaviours the addendum names, pinned: the %cI date form with offsets (git 2.56 prints a UTC date as `...Z` and others as `+02:00`), ambiguous short sha, the unreachable commit (a real commit on an unmerged branch), message without the card number (no number, and Card 2011 against card 201).

### D314 (c): attempts on the rows the design calls unreachable or leaves open

- Row 7 (cat-file exit != 0): a real attempt in a temp folder, `git cat-file --batch` outside a repository: `fatal: not a git repository`, exit 128 (reachable; the real `command` turns it into RuntimeError). With empty stdin inside a repository: exit 0, empty output (row 6 reachable). Output header forms seen: `nosuch missing`, `<40hex> missing`, `<sha> tree 29`, `<sha> blob 2`, `<sha> commit 128`. The ambiguity header form (`<prefix> ambiguous`) was not captured; the test builds a real ambiguity (a blob whose sha shares the commit's 4 first characters, found by hashing, written with hash-object in a temp repository) and git rev-parse confirmed it ambiguous, so the row is reachable.
- Raw committer line: `committer n <a@b.c> 1769898600 +0200` while `%cI` printed `2026-02-01T00:30:00+02:00`; the green must convert timestamp plus offset itself and keep UTC dates equal to the instant (git prints `Z` for them; fromisoformat handling in the check accepts both).
- Discrepancy with the addendum: a rev-list failing with a CalledProcessError is NOT caught by run_check today (its except tuple is OSError, ValueError, RuntimeError, TypeError, AttributeError, KeyError), unlike the table's "exits 1, no traceback"; read from the code, not run; I pinned only RuntimeError and OSError for that row. The same applies to a CalledProcessError out of cat-file, which the green must catch itself (test row 7 pins exit 1 and no traceback for it).
- Today's behaviours that differ from the design's prose, pinned as they are: a ref such as HEAD~1 is accepted as evidence and a blob, tree, missing object, ambiguous abbreviation and a message without the card number all give the same single line `... evidence <value> is not a reachable matching commit`.

### Hostile-input list answers (also in the commit body, D167)

- Criterion 1, disabled: n/a: the check has no switch to turn the reading off.
- Criterion 1, unknown file: EvidenceHostileInputTests.test_unknown_files_under_the_records_folder_are_ignored.
- Criterion 1, repeated: EvidenceHostileInputTests.test_repeated_record_keeps_the_earliest_adding_commit_and_date.
- Criterion 1, reordered: EvidenceHostileInputTests.test_records_committed_out_of_card_order_are_compared_in_history_order.
- Criteria 2 and 3: no list input.

### The 18 tests and their results (W = worktree with the first green's change; M = scratch copy of main's scripts/mob_process.py)

1. EvidenceCallCountTests.test_evidence_reads_are_one_cat_file_and_no_merge_base_rev_parse_or_show: W FAIL, M FAIL (predicted: W counts for 2 records {rev-list 1, log 1, merge-base 6, show 12, rev-parse 6}, for 6 records merge-base 18, show 36, rev-parse 18; M the same but log 4 and 12).
2. EvidenceCallCountTests.test_only_decision_evidence_makes_no_evidence_reads: W ok, M ok (characterisation).
3. EvidenceFixtureTests.test_valid_evidence_is_accepted_whatever_form_it_is_cited_in: W ok, M ok.
4. test_unreachable_commit_is_not_a_reachable_matching_commit: W ok, M ok.
5. test_missing_object_or_ref_is_not_a_reachable_matching_commit: W ok, M ok.
6. test_blob_or_tree_cited_as_evidence_is_not_a_reachable_matching_commit: W ok, M ok.
7. test_ambiguous_short_sha_is_not_a_reachable_matching_commit: W ok, M ok.
8. test_message_without_the_card_number_is_not_a_reachable_matching_commit: W ok, M ok.
9. test_committer_date_after_issue_closure_is_reported: W ok, M ok.
10. test_committer_date_is_compared_as_an_instant_in_gits_cI_form: W ok, M ok.
11. test_committer_date_before_the_previous_record_is_reported: W ok, M ok.
12. test_commit_cited_by_two_cards_is_reported_as_reused_whatever_form_each_cites_it_in: W ok, M ok.
13. test_a_record_citing_its_own_commit_is_reported: W ok, M ok.
14. EvidenceHostileInputTests.test_unknown_files_under_the_records_folder_are_ignored: W ok, M ok.
15. test_repeated_record_keeps_the_earliest_adding_commit_and_date: W ok, M ok.
16. test_records_committed_out_of_card_order_are_compared_in_history_order: W ok, M ok.
17. EvidenceGitFailureTests.test_failing_ancestry_map_is_reported_as_unreadable_input: W ok, M ok.
18. test_failing_evidence_batch_is_contained: W ok, M ok (vacuous today, binds the green).
Whole file on W: 29 tests, FAILED (failures=4): the call-count test (3 subtest failures, one test) and test_worktree_check_finishes_in_under_30_seconds (194 s for 65 records, the first green's known blocker); the other 25 pass, including the baseline equality. On M the worktree classes were not run (the scratch folder is not a repository); only the 18 new tests were, 17 ok and the call-count test failing.

Next: the second green, started by the facilitator resuming the developer after the coach's verdict (D320, AC-152).

## Boundary test B1 (ctx-536r3)

Claude sonnet, claude-sonnet-5-5, context ctx-536r3, fresh. Worktree ~/projects/wt-536, branch card-536, started at b1a9a69 (the second green). Commit: 1f4bd252606b7abad885abad971fe582ebddb165 (local only, no push, no gh or network call), tests/test_mob_process_536.py only (71 lines added: class AnnotatedTagEvidenceBoundaryTests, one test, test_b1_annotated_tag_cited_as_evidence_keeps_todays_own_commit_and_reuse_results). Written 2026-11-29T05:26:04Z (date -u).

### Today's output as established (D314 (c): the real attempt)

I ran the scenario on a scratch copy of main's scripts/mob_process.py (a temp folder outside the repository, extracted with git archive main, with the test file copied beside it). Note 3 said today's check keeps the message and date from the tag's commit. The real attempt shows otherwise: `git show -s --format=%cI <annotated tag>` prints the tag's header (`tag <name>`, `Tagger: ...`, the tag message) before the commit's date, so `dt.datetime.fromisoformat` raises ValueError on that text. Main's order inside the evidence loop is merge-base, show %B (matches, because the commit message is in the output), rev-parse, own-commit comparison (tag sha, no finding), show %cI (the ValueError), so the reuse comparison is never reached. run_check does not catch ValueError, so the whole check ends with one annotation line and exit code 1 for every one of the three scenarios:

    ::error::mob-process: check could not read its input: ValueError("Invalid isoformat string: 'tag own-tag\\nTagger: Mob <mob@example.com>\\n\\nannotated own-tag\\n2026-01-10T00:00:00+00:00'")

(the tag name and the date change with the scenario: shared-tag, the shared commit's date; the trailing Z is swapped for +00:00 by the check before parsing). No "is the record's own commit" line, no "is reused by" line and no Card line at all is printed. The exit code is 1 (it is 1 anyway in the fixtures, from the MOB.md the fixture lacks). So the premise of Note 3 (own-commit and reuse comparisons use the tag object's sha) is true of the comparisons but they are unobservable today: the date read aborts the check first. Flag for the coach and the facilitator: the green fix "compares the tag object's sha as today" is not enough to reproduce today's output; to match main, an annotated tag cited as evidence must end the check with the ValueError line above (the tag header text from `git show` of the tag must reach the date parser), or the facilitator must change what B1 pins.

### What B1 does

Three scenarios, each in its own temporary repository, each asserting exit code 1, exactly one occurrence of the line above (built from the tag name, the Mob tagger and the commit's %cI, not copied from git's output), no line containing "is the record's own commit" or "is reused by", and no Card 201 or Card 202 line: (a) card 201's red seat cites annotated tag own-tag, which points at the record's own adding commit; (b) card 201 cites annotated tag shared-tag and card 202 cites the same commit by its plain sha; (c) both cards cite shared-tag.

### Runs (times from date -u)

- Main's scratch copy (script from main, only the B1 class): 05:22:34Z to 05:22:45Z, Ran 1 test in 10.4 s, OK. (An earlier version of B1, written before the real attempt on the assumption in Note 3, failed on this copy at 05:20:31Z to 05:20:43Z with the reuse line missing; that failure is what showed the ValueError, and the test was rewritten.)
- Worktree at b1a9a69 (the test file edited, not yet committed; only the B1 class): 05:22:45Z to 05:22:48Z, Ran 1 test in 2.5 s, FAILED (failures=1): `AssertionError: 1 != 0 : ::error::mob-process: Card 201 evidence own-tag is the record's own commit` (b1a9a69 peels the tag to its commit, so the check does not abort and prints the own-commit finding). Scenarios (b) and (c) did not run on b1a9a69 because the first assertion stops the test; by the code (resolved is the commit's sha) they would print "is reused by Card 201" lines and no ValueError, so they differ too.
- Whole file on the worktree: `python -m unittest tests.test_mob_process_536`, 05:22:53Z to 05:25:07Z, Ran 30 tests in 133.0 s, FAILED (failures=2): B1, and test_worktree_check_output_and_exit_code_equal_the_baseline. The 28 others pass, including the 30 s test.
- The baseline test failure is not from B1 and I did not fix it (it needs a change to what is pinned or a MOB.md regeneration, outside my task): the check on the worktree's own history now prints one more line, `::error::mob-process: MOB.md is 4 non-MOB commits stale (maximum 3)`, because MOB.md's as_of is now 4 commits behind HEAD b1a9a69 (it counts commits, so my commit makes it 5, and the baseline file will keep disagreeing until MOB.md is regenerated or the baseline is re-pinned). It passed at 05:08Z only because the second green was not yet committed. So the instruction "every test passes except B1" holds for 28 of 30; the other one fails for the staleness count. Flag for the facilitator.

### Notes on my own conduct

- Every file in the repository was written with the edit tool. One shell heredoc attempt (a debugging script under /tmp) was refused by the permission classifier before it ran, and no file resulted (checked with ls); I redid it with the file tool in the user temp folder, outside the repository. In the repository I once ran `git checkout -- tests/test_mob_process_536.py` to drop my own first draft (not committed), as the rule says, and redid the change with the edit tool. The scratch copy of main's script and the copy of the test beside it were made with git archive and cp (copies of committed or edit-tool-written files), in temp folders outside the repository.
- No push, no gh or network call; every git call in the test runs inside its temporary directory; no delete outside temp folders; nothing under holdouts-unsealed was opened.

## Characterisation compared live (ctx-536r3)

Slice Note 4. Commit 4c2b887109b98177a73c7523995325bcdd4b55f3 on card-536 (local only, no push, no gh or network call), tests/test_mob_process_536.py only (28 insertions, 11 deletions), written 2026-11-29T06:03:47Z (date -u).

Change: test_worktree_check_output_and_exit_code_equal_the_baseline is now test_worktree_check_output_and_exit_code_equal_main_checks_run_live. It reads main's scripts/mob_process.py with `git show main:scripts/mob_process.py` (a read in the worktree), writes it with Path.write_bytes into a temporary folder, loads it as a second module, and runs main's run_check then, straight after, the worktree's run_check (a fresh run, not the cached one), both on the worktree checkout with the same issues (built from the records, no network) and the same kind of git callable; it asserts the exit codes and the output lines equal. Its Given/When/Then comment and the file's header docstring are updated. All edits were made with the edit tool; no file was written through a shell string (the run logs in /tmp are shell redirections of test output, not authored files).

Run: `python -m unittest tests.test_mob_process_536`, 05:39:54Z to 06:03:15Z, Ran 30 tests in 1400.4 s, FAILED (failures=1): only B1 (test_b1_annotated_tag_cited_as_evidence_keeps_todays_own_commit_and_reuse_results). The live comparison passed (with the MOB.md staleness line present in both outputs), and the 30 s test passed.

Two things for the facilitator and the coach: (1) the live comparison runs main's check, which took about 1177 s on this machine before the card, so this one test now takes about 20 minutes and the whole file 23 minutes; the 30 s bound still holds for the new check, but the file is slow to run until the card merges. (2) tests/mob_process_536_baseline.txt and the BASELINE constant are no longer used by any test; I kept the file and the constant (deleting a tracked file was outside my task), so removing them is a follow-up for whoever may delete.

Next: the green fix for B1, started by the facilitator resuming the developer after the coach's verdict (AC-152).

## Boundary tests BT1 to BT3 (ctx-536r3)

Claude sonnet, claude-sonnet-5-5, context ctx-536r3, fresh. Worktree ~/projects/wt-536, branch card-536, started at 59a3d04. Commit: 60f2e19f749f08f683588a4874267182a556e84c (local only, no push, no gh or network call), tests/test_mob_process_536.py only (79 lines added: class ReviewBoundaryTests, three tests), written 2026-11-29T09:16:20Z (date -u). The tests follow QA's review (review.md, "Boundary tests asked for"), each with a Given/When/Then comment naming its id and the review. One departure in BT1: a record cannot hold the sha of its own adding commit, so the draft's adding commit and the 2026-01-03 commit are cited by lightweight tags (draft-add, second-add) and the expected line names the tag as written: "Card 201 evidence draft-add is the record's own commit" (the test asserts that the commit `--follow` gives is the draft's adding commit).

Every git call runs in a temporary repository. Scratch folders (under the system temp folder): one with main's script from `git archive main`, and three copies of 59a3d04's script each carrying one mutant, edited with the edit tool on the scratch copy only: R1 (`renamed.update(...)` replaced by `pass`), R5 (the `in records` condition removed), D3 (regex `^committer` turned into `^author`). The test file was copied beside each script with cp.

| id | main's check | worktree (59a3d04) | mutant (its row) | times (date -u) |
|----|--------------|--------------------|------------------|-----------------|
| BT1 | ok | ok | FAIL on R1: expected the draft-add line, got the second-add line (the 2026-01-03 commit) | main 08:51:08Z to 08:51:23Z; R1 08:51:23Z to 08:51:35Z |
| BT2 | ok | ok | FAIL on R5: expected no line, got "Card 203 evidence <sha> predates Card 201's record" | R5 08:51:35Z to 08:51:45Z |
| BT3 | ok | ok | FAIL on D3: expected the "dated after issue closure" line, got none | D3 08:51:45Z to 08:51:55Z |

Each mutant fails only its own test; the other two pass on it. Worktree run of the three: 08:51:55Z to 08:52:06Z, 3 tests OK.

Fast set on the worktree (every class except WorktreeCharacterisationTests, which holds the live comparison, the 30 s test and the fixed-log-calls test), 08:52:12Z to 08:54:18Z: Ran 30 tests in 125.8 s, OK.
Full file, `python -m unittest tests.test_mob_process_536` with PYTHONDONTWRITEBYTECODE=1, 08:54:25Z to 09:15:55Z: Ran 33 tests in 1289.6 s, OK (B1 now passes on 59a3d04, the live comparison and the 30 s test included).

Conduct: every file in the repository and every mutation was written with the edit tool; no file was written through a shell string, heredoc, sed or one-liner (the shell made the scratch folders with mkdir, cp and git archive, and redirected test output into logs in the temp folder). No push, no gh or network call, no delete outside temp folders, nothing under a holdouts-unsealed path opened.

Next: QA's re-check of BT1 to BT3, then the refactor by the developer, started by the facilitator after the coach's verdict (D308, D310).
