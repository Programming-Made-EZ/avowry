## Red (ctx-462r)
Test file: tests/test_rerank_462.py in ~/projects/wt-462 (branch card-462). Fakes only; no gh or network call. Run read from `date -u` at 2026-11-28T02:04:35Z (when read).

Failures today (python -m unittest tests.test_rerank_462 -v):
- RankedItemWithoutCardNumber.test_plan_raises_value_error_naming_the_issue: AssertionError: plan() raised KeyError: KeyError(None) instead of a ValueError naming #422
- RankedItemWithoutCardNumber.test_main_prints_error_naming_the_issue_and_exits_non_zero: AssertionError: '#422' not found in 'ERROR: card 001 is not on the board\n'
- LightPagedBoardRead.test_dry_run_reads_the_board_with_paged_api_graphql_and_no_body: AssertionError: 0 not greater than or equal to 2 : the board read must follow hasNextPage over both pages
- LightPagedBoardRead.test_no_project_item_list_view_or_field_list_call: AssertionError: [] is not true : the board was not read with api graphql
- LightPagedBoardRead.test_printed_changes_match_plan: AssertionError: 2 != 0 (exit code)
- LightPagedBoardRead.test_apply_writes_each_change_with_ids_from_the_graphql_read: AssertionError: 2 != 0 (exit code)
- RateLimitAndPartialWrites.test_rate_limit_on_the_board_read_names_it_and_writes_nothing: AssertionError: [] is not true : the board was not read with api graphql
- RateLimitAndPartialWrites.test_failure_on_second_edit_stops_and_says_how_many_were_written: AssertionError: 0 != 2 : no write may follow the failed one
- RateLimitAndPartialWrites.test_dry_run_and_applied_run_print_the_same_planned_changes: AssertionError: [] is not true : the dry run printed no planned change

Passing today (characterisation): test_board_without_such_item_plans_as_before, test_unranked_item_without_card_number_does_not_stop_the_plan.

Summary line: FAILED (failures=9)   (Ran 11 tests)
Existing rerank tests: tests.board.test_board_newcard: Ran 10 tests, OK.

## Red repair: Given/When/Then comments (ctx-462r)
Added a Given/When/Then comment block (with the criterion it covers) to all 11 tests in tests/test_rerank_462.py, per TEAM_WORKING_AGREEMENT.md line 88; no assertion, fixture or test name changed. Rerun: Ran 11 tests, FAILED (failures=9); same two passing tests (test_board_without_such_item_plans_as_before, test_unranked_item_without_card_number_does_not_stop_the_plan). Time read from `date -u` at the rerun: 2026-11-28T02:09:36Z (when read).

## Old RerankTests fake updated for the graphql read (ctx-462r)
tests/board/test_board_newcard.py only: FakeGH gained a graphql_board() helper and an `api graphql` branch serving the paged-shape response (data.organization.projectV2 with id PVT_1, the Rank field id from FIELDS, one page of nodes built from self.items). 17 lines added, none removed; no assertion, test name or expected ordering changed; none of the five assertions checked an old call. File kept LF (a first write had converted it to CRLF; restored). rerank.py untouched.
Runs with the developer's green in place: `python -m unittest tests.board.test_board_newcard`: Ran 10 tests, OK. `python -m unittest tests.test_rerank_462`: Ran 11 tests, OK.
Time read from `date -u`: 2026-11-28T02:13:59Z (when read).
