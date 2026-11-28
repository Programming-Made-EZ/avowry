# Card 463 QA review (ctx-463q)

Seat: claude opus (claude-opus-5-5), fresh, QA reviewer, read-only on ~/projects/wt-463 (branch card-463; range main...card-463: red 50ba817, green beaacbd, refactor 22b603b). Review started 2026-11-28T08:51:13Z and this file was written after 2026-11-28T08:57:05Z (both read from `date -u`).

## Revert table (D304)

Each revert was applied to a scratch copy outside the repository (a temporary folder holding copies of scripts/check-retro-followups.py, tests/test_retro_followups_463.py, checklists/done-retro.md and docs/retros/), one at a time. The tests were run there with `python -m unittest tests.test_retro_followups_463`, and the file was restored after each run. The copy passed 10 of 10 before the first revert and after the last. The worktree was never edited. "Real exit" is `python scripts/check-retro-followups.py` on the copied real folder.

| # | Revert | Tests that failed it | Real exit |
|---|---|---|---|
| S1 | Section heading never matches | 8 (every criterion 1 and 2 test except the missing-section test) | 1 |
| S2 | Section never ends (runs to end of file) | test_real_retros_folder_passes_with_no_argument only | 1 |
| S3 | Any non-blank line counts as a follow-up (prose too) | test_section_with_no_follow_up_lines..., test_section_where_every_line..., test_real_retros_folder... | 1 |
| S4 | Section also ends at a level-3 heading | passed all | 0 |
| I1 | #id rule removed | test_line_with_neither..., test_section_where_every_line..., both no-argument fixture tests, test_real_retros_folder... | 1 |
| I2 | Any `#` passes (no digits needed) | **passed all** | 0 |
| I3 | Any digits pass (no `#` needed) | **passed all** | 0 |
| N1 | Reasoned-none rule removed | test_section_where_every_line..., test_real_retros_folder... | 1 |
| N2 | Minimum lowered to 2 words | test_none_with_a_reason_of_fewer_than_three_words... | 0 |
| N3 | Minimum lowered to 1 word | test_none_with_a_reason_of_fewer_than_three_words... | 0 |
| N4 | Minimum raised to 4 words | **passed all** | 0 |
| N5 | Minimum raised to 5 words | **passed all** | 0 |
| N6 | Colon after `none` made optional (`none because ...` passes) | **passed all** | 0 |
| N7 | `none:` matched case-sensitively | passed all | 0 |
| B1 | Bare none passes | test_bare_none..., test_none_with_a_reason_of_fewer..., test_with_no_argument_a_failing_new_retro... | 0 |
| B2 | Bare none reported with the "neither" message | passed all | 0 |
| B3 | Bare none reported on the heading line, not its own | test_bare_none..., test_none_with_a_reason_of_fewer..., test_with_no_argument_a_failing_new_retro... | 0 |
| E1 | Empty section passes | test_section_with_no_follow_up_lines... | 0 |
| E2 | Empty section names line 1, not the heading | test_section_with_no_follow_up_lines... | 0 |
| E3 | Missing section passes | test_retro_with_no_follow_ups_section... | 0 |
| E4 | Missing section reported with no line number | passed all | 0 |
| D1 | Cutoff moved to 2026-11-28 | test_with_no_argument_a_failing_new_retro... | 0 |
| D2 | Cutoff moved to 2026-11-26 | test_with_no_argument_a_failing_new_retro..., test_with_no_argument_only_retros_dated... | 0 |
| D3 | `>=` becomes `>` | test_with_no_argument_a_failing_new_retro... | 0 |
| D4 | File-name date wins over the Date: line | **passed all** | 0 |
| D5 | Date: line ignored (file name only) | **passed all** | 0 |
| D6 | File-name fallback removed (Date: line only) | **passed all** | 0 |
| D7 | Undated retros are checked too | test_real_retros_folder... | 1 |
| A1 | No-argument scan checks nothing | test_with_no_argument_a_failing_new_retro... | 0 |
| A2 | No-argument scan ignores the date | test_real_retros_folder..., both no-argument fixture tests | 1 |
| A3 | `--root` ignored | test_with_no_argument_a_failing_new_retro... | 0 |
| A4 | Explicit paths filtered by date too | passed all | 0 |
| A5 | Scan stops after the first failing file | **passed all** | 0 |
| X1 | A failure exits 2 | 6 (every exit-1 test) | 0 |
| X2 | A failure exits 0 | 6 (every exit-1 test) | 0 |
| X3 | Findings printed to stdout, not stderr | passed all | 0 |
| X4 | Findings name the file but no line | 5 (every line-naming test) | 0 |
| X5 | Only the first finding in a file printed | **passed all** | 0 |
| C1 | Checklist line removed | test_done_retro_checklist... | 0 |
| C2 | `Evidence:` becomes `Gate:` | test_done_retro_checklist... | 0 |
| C3 | Script name dropped | test_done_retro_checklist... | 0 |
| C4 | `#id` wording dropped | test_done_retro_checklist... | 0 |
| C5 | `none: <reason>` wording dropped | test_done_retro_checklist... | 0 |
| C6 | `Gate:` added beside `Evidence:` | test_done_retro_checklist... | 0 |
| C7 | `Evidence:` label dropped, name kept | test_done_retro_checklist... | 0 |

What to do about each "passed all" row in code a criterion depends on:
- I2, I3 (criterion 1 names `#<digits>`): add a test in this card. Two fixture bullets, `- see the #id column` and `- card 514`, would each have to exit 1. The code is right today, but no test pins the digits or the `#`.
- N4, N5 (criterion 1 says "at least 3 words"): add a test in this card. A reason of exactly 3 words must exit 0 (the boundary's passing side). Only the failing side (2 words) is tested now.
- N6 (criterion 1 names `none: <reason>`): follow-up card. `- x: none because it was fixed already` is refused today (checked by hand, exit 1 with the short-none message), but no test pins the colon.
- D4, D5, D6 (criterion 2 "dated"; the architect's section 1 makes the Date: line win): add a test in this card. One fixture named `card-9003-2026-11-01.md` with `Date: 2026-11-28` and a bad bullet must be checked, and one named `card-9004-2026-11-28.md` with `Date: 2026-11-01` must be skipped. Every fixture and real retro today has a file-name date that matches its Date: line, so neither source is tested.
- A5, X5 (criterion 2 "naming each failing file and line"): add a test in this card. Put two failing new retros, one with two bad bullets, in one fixture folder and assert all three findings. The code is right today (checked by hand: card-1 and card-2 both named; f.md lines 7 and 8 both named).
- S2: follow-up card (or this card if the test is being opened anyway). Only the real-folder test catches it, through card-462's next section, which holds no bullets either. A fixture whose next `##` section holds a bad bullet would pin it without depending on real retros.
- S4, N7, B2, E4, X3, A4: no test needed. These are design details that no criterion states (the level-3 ending, case, message wording, line number of the missing-section finding, which stream the findings go to, and date filtering of explicit paths).

## Verdict

SIGN-OFF

Every criterion holds on the code, and every piece of it has at least one test that fails on a revert of its main rule. The gaps above are boundary and precedence tests on code that is correct today, so none is BLOCKING.

## Findings

1. MINOR, tests/test_retro_followups_463.py:69-145 (criterion 1). The `#<digits>` shape and the passing side of the 3-word boundary are untested (rows I2, I3, N4, N5). Add the two fixtures named above in this card.
2. MINOR, tests/test_retro_followups_463.py:154-186 against scripts/check-retro-followups.py:44 (criterion 2). Nothing tests that the Date: line wins over the file name, or that the file name is used without one (rows D4 to D6). Add the two mismatched fixtures in this card.
3. MINOR, tests/test_retro_followups_463.py:168-186 (criterion 2, "each failing file and line"). Every fixture has one failing file holding one bad bullet (rows A5, X5). Add a two-file, three-finding fixture in this card.
4. MINOR, scripts/check-retro-followups.py:28 and 60, follow-up card. A bullet passes on any `#\d+` anywhere in it. That covers a `#id` plus a bare `none` (`- both #5 and none` exits 0), and also a prose mention such as `- the 15 failures from card 201 (#447 lists them) are still unfiled` (exits 0, checked by hand). On the question asked: passing `#id` plus bare `none` is right under criterion 1. The pass clause is "every bullet line carries a `#id` or a reasoned `none: ...`", and such a line carries a `#id`. Reading the bare-none refusal as overriding it would contradict that clause, and card-462's line 58 legitimately carries both (as a reasoned none). The weakness is wider than the coach's case: the check proves that a card number appears, not that the follow-up was filed to it. Card 463 rules that the board is not read here. A follow-up card could require the `#id` at the end of the line (as both real retros write it) or after a colon.
5. MINOR, scripts/check-retro-followups.py:34 and 81, follow-up card. The file-name fallback matches only `card-<n>-<date>.md`. A new retro named like the existing `process-2026-10-26.md`, with no Date: line, is skipped with no message (checked with a `process-2026-11-30.md` fixture). Also, `--root` on a folder with no docs/retros/ exits 0 silently (checked). Either could let a check pass that never ran. A note on stderr for skipped undated files, or exit 1 when the folder is missing, would fix it.
6. MINOR, scripts/check-retro-followups.py:67, follow-up card. A path that does not exist (or a non-UTF-8 file) gives a Python traceback and exit 1, not a `<file>:<line>: <reason>` line. The exit code is still right, but the error format is broken for that case.
7. MINOR, scripts/check-retro-followups.py:51-55, note only. A follow-up whose `#id` sits on a wrapped continuation line is refused, because only the bullet's first line is read (checked: exit 1). This is the safe direction, and both real retros keep each bullet on one line. A bullet inside a fenced code block in the section counts as a follow-up.

The other points asked about:
- Exit codes and error format: 0 when every checked retro passes, 1 otherwise. Findings go to stderr as `<file>:<line>: <reason>`, one per line, every finding in every file, as architect section 4 says. The four messages match section 4 word for word. The file is printed as given on the command line, or as the full path under `--root` when scanning. The only exception is finding 6.
- Real docs/retros: `python scripts/check-retro-followups.py` exits 0 in the worktree. Only card-201-2026-11-27.md and card-462-2026-11-28.md are checked. No dated card retro has a file name that disagrees with its Date: line. The undated files (catch-up, experiments, process, seeds, usable-v1) are skipped, and reverting that skip (D7) breaks the real folder.
- loop_checklists.py: `python ~/mob-crosscli/loop_checklists.py ~/projects/wt-463/checklists` exits 1 with exactly the 5 older decider.md findings (the gate-script name in the decisions-index item; 'voters are the declared roles', '<role> (<model>): vote' and 'probe evidence' losing mob_process.py record; 'tally groups by role' not its own item). It reports nothing for done-retro.md.
- Runs in the worktree: `python -m unittest tests.test_retro_followups_463` gave 10 tests, OK. `python -m unittest tests.test_mob_process` gave 86 tests in 97.454s, OK (finished before 2026-11-28T08:56:54Z from `date -u`). `git status --short` was empty after the review.
- Scope: the diff touches only scripts/check-retro-followups.py (new), tests/test_retro_followups_463.py (new) and one line of checklists/done-retro.md, all inside the slice's scope window. mob_process.py, hooks, retros and mob-defaults are untouched.

## Not checked

- The full Python suite, dotnet, and the merged-main gate under the heavy lock. These are D296's gate, not this review (no dotnet allowed).
- Whether a retro written by the real facilitator follows the checklist line. No retro since the green exists yet.
- loop_checklists.py's internals. It was run only as a black box against the baseline.
- Whether the filed `#id`s in card-201's and card-462's retros exist on the board (outside the card, no network).
- The refactor's six-fixture byte-identity claim (green-record.md) was not rerun. The revert table ran on the refactored file only.
