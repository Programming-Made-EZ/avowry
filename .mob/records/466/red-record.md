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
