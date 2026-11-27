
## Red: INDEX Discussion column (D298, ctx-dr1)

Record written 2026-11-27 22:08 UTC (from date -u, after the runs; the run times themselves were not taken from the clock). File changed: tests/test_decisions_split.py (new class IndexDiscussionColumnTests, 4 tests; no production code touched).

Run before: `python -m unittest tests.test_decisions_split` -> Ran 9 tests, OK.
Run after: `python -m unittest tests.test_decisions_split` -> Ran 13 tests, FAILED (failures=11: 3 plain failures plus 8 subtests of the refusal test).

Tests and failure messages:
- test_index_table_has_a_discussion_column_with_a_link_when_present_and_an_empty_cell_when_absent: AssertionError: '| ID | Title | Area | Status | Discussion |\n| --- | --- | --- | --- | --- |\n' not found in the index (table still has four columns).
- test_discussion_field_changes_nothing_outside_the_table: AssertionError: '[#123](https://github.com/Programming-Made-EZ/avowry/discussions/123)' not found in the All decisions section (link not rendered).
- test_check_refuses_a_discussion_value_that_is_not_the_exact_discussions_url_and_names_the_decision (8 subTests: commit link, http scheme, trailing slash, non-digits, empty number, other org, other host, trailing text): AssertionError: 0 == 0 : check accepted discussion value <value>.
- test_check_accepts_the_exact_discussion_url_once_the_index_is_rebuilt: AssertionError: '[#123](https://github.com/Programming-Made-EZ/avowry/discussions/123)' not found in the built index.

## Green: INDEX Discussion column (D298, ctx-dg1)

Record written 2026-11-27 22:16 UTC (time read from date -u after the runs; the run times themselves were not taken from the clock). Production code only; no test changed.

Diff summary:
- scripts/decision_files.py: new DISCUSSION_URL regex (exact https://github.com/Programming-Made-EZ/avowry/discussions/<digits>, matched with fullmatch); render_index adds a "Discussion" column header and separator to "All decisions", and each row ends with `[#NNN](URL)` when areas.json has a valid "discussion", else an empty cell.
- scripts/check-decisions-index.py: imports DISCUSSION_URL; for any areas.json entry with a "discussion" key that is not a string matching it exactly, adds the error "<id> discussion must be exactly https://github.com/Programming-Made-EZ/avowry/discussions/<digits>".
- docs/decisions/INDEX.md rebuilt once: 291 added lines (new header, separator, one row per each of 289 decisions with an empty Discussion cell); no decision has a "discussion" field.

Run before (red): `python -m unittest tests.test_decisions_split` -> Ran 13 tests, FAILED (failures=11).
Run after: `python -m unittest tests.test_decisions_split` -> Ran 13 tests, OK.
`python scripts/build-decisions-index.py` -> exit 0. `python scripts/check-decisions-index.py` -> "decision index: 289 records across 5 areas, passed".
