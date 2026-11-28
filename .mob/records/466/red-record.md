# Card 466 red record (claude sonnet, claude-sonnet-5-5, ctx-466r, fresh)

Worktree ~/projects/wt-466, branch card-466. Times from `date -u`, 2026-11-28.

## Baselines (before any test was written)

- `python -m unittest tests.test_retro_followups_463 tests.test_mob_process`: started 10:51:54Z, finished 10:53:41Z (about 107 s). Ran 104 tests, OK.
- `python ~/mob-crosscli/loop_checklists.py ~/projects/wt-466/checklists`: ran at 10:53:41Z. Exit 1, 5 older decider.md problems (check-decisions-index.py is not a gate script; four ruling items lost what the template gives them).

## New tests: tests/test_retro_pick_466.py, 13 tests, run 10:54:35Z to 10:54:36Z, 13 FAILED, 0 passed

Twelve fail with "scripts/check-retro-pick.py does not exist yet" (the script is absent); one fails because the checklist line is unchanged.

Criterion 1:
1. test_pick_with_decider_and_counted_tally_exits_0: script absent.
2. test_pick_with_no_d_number_exits_1_naming_the_missing_decider: script absent.
3. test_pick_with_a_d_number_and_no_tally_exits_1_naming_the_missing_tally: script absent.
4. test_pick_with_tally_where_n_is_more_than_m_exits_1: script absent.
5. test_retro_with_no_pick_section_exits_1_naming_the_missing_section: script absent.

Criterion 2:
6. test_reasoned_none_exits_0: script absent.
7. test_bare_none_exits_1_saying_the_reason_needs_3_words: script absent.
8. test_decider_missing_from_the_index_exits_1_naming_d999: script absent.
9. test_adopting_decider_is_the_one_after_adopted_as_not_an_earlier_mention: script absent.

Criterion 3:
10. test_retro_dated_before_the_cutoff_is_not_checked: script absent.
11. test_a_retro_dated_on_the_cutoff_is_checked: script absent.
12. test_the_real_retros_folder_exits_0_with_no_argument: script absent (after the green it also needs the card 462 and 463 retro one-line corrections; expected).
13. test_done_retro_checklist_names_the_script_as_evidence_on_the_decider_pick_line: checklists/done-retro.md names scripts/check-retro-pick.py on 0 lines, expected 1.

No test passed before the green; no characterisation test.

## Commit

54a2c7f5cf6e7944fa66dba125a7724515f0ea7f on card-466 (only tests/test_retro_pick_466.py; local commit, no push).

Next: the green, started by the facilitator seating the developer (D308).

## Boundary tests (ctx-466r2)

Test author: claude sonnet, claude-sonnet-5-5, ctx-466r2, fresh. Boundary tests B1 to B9 (declared in slice Amendment 1, exactly as review.md gives them) added to tests/test_retro_pick_466.py in ~/projects/wt-466 (branch card-466, on the green fix d045107). Only that file changed. Each test has a Given/When/Then comment naming its B id and mutations. They passed on arrival, by design.

Method: the worktree's scripts/, checklists/, docs/ and tests/ were copied to a scratch folder (~/AppData/Local/Temp/mut466/root); each mutation was written into the scratch copy of scripts/check-retro-pick.py (M19 to M21 override REASONED_NONE inside it), `python -m unittest tests.test_retro_pick_466` was run there, and the original was put back. The worktree was never mutated.

### Revert table (run 11:43:53Z to 11:45:30Z, times from date -u)

| B id | mutation | result |
|---|---|---|
| B1 | M04 section ends only on a level-1 heading | B1 failed (only B1) |
| B1 | M05 section never ends | B1 failed (only B1) |
| B2 | M06 adopted-as rule removed | B2 failed (only B2) |
| B2 | M07 optional "Decider " dropped from adopted-as | B2 failed (only B2) |
| B3 | M08 fallbacks removed | B3 failed (only B3) |
| B3 | M10 DECIDER_WORD fallback removed | B3 failed (only B3) |
| B4 | M18 n<=m compared as text | B4 failed (only B4) |
| B5 | M19 reasoned none: 2 words enough | B5 failed, plus one other test |
| B5 | M21 any "none:" passes | B5 failed (only B5) |
| B6 | M20 reasoned none: 5 words needed | B6 failed, plus one other test |
| B7 | M25 INDEX lookup plain substring | B7 failed (only B7) |
| B7 | M26 INDEX `[\]/]` terminator dropped | B7 failed (only B7) |
| B8 | M35 retro path arguments ignored | B8 failed (with B1, B5, B7, B9 and other tests) |
| B9 | M39 `--root` default parents[0] | B9 failed (only B9) |

Baseline (unmutated) in the scratch copy: 22 OK at 11:43:53Z and 11:45:30Z. Every B test failed on every mutation review.md names for it.

### Runs

- 11:45:34Z: `python -m unittest tests.test_retro_pick_466` in ~/projects/wt-466: Ran 22 tests, OK (13 + 9).
- 11:45:38Z: `python -m unittest tests.test_retro_followups_463`: Ran 18 tests, OK.

### Commit

056c056 on card-466: "Card 466 boundary tests B1 to B9 (claude-sonnet-5-5, ctx-466r2, declared in slice Amendment 1, each proven by the mutations it catches); 22 of 22 OK; local commit only". Local only, no push. `git -C ~/projects/wt-466 status --short` empty at 11:46Z.

Next: the refactor, started by the facilitator seating the developer after the coach's verdict (D308, AC-099).
