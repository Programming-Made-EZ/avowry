# Card 466 green record (claude sonnet, claude-sonnet-5-5, ctx-466g)

Worktree ~/projects/wt-466, branch card-466. Times from `date -u`, 2026-11-28.

Counts checked first: card 462 Decider tally section D304 = 6 Yes; card 463 D308 = 5 Yes. Both match the slice.

Changes: scripts/check-retro-pick.py (new; imports check-retro-followups.py by file path, which is unchanged); checklists/done-retro.md line 12 (design's exact line); one-line tally corrections in the card 462 and 463 retros.

Runs:
- `python -m unittest tests.test_retro_pick_466`: 10:56:57Z to 10:57:00Z, 13 tests OK.
- `python -m unittest tests.test_retro_followups_463 tests.test_mob_process`: 10:57:04Z to 10:58:52Z, 104 tests OK.
- `python scripts/check-retro-pick.py`: 10:58:52Z, exit 0.
- `python scripts/check-retro-followups.py`: 10:58:52Z, exit 0.
- `python ~/mob-crosscli/loop_checklists.py ~/projects/wt-466/checklists`: 10:58:53Z, the 5 older decider.md problems PLUS ONE NEW: "done-retro.md: the ruling item 'decider pick' lost what the template gives it: its evidence ('the tally in the retro'; a mob may add to it, never swap it)". Cause: the design's exact line 12 replaces the evidence "the tally in the retro" instead of adding to it. The 13 tests still pass either way (they need "Evidence: `scripts/check-retro-pick.py`" before the script name). Not fixed, since the task fixed the line; a facilitator decision is needed (for example "Evidence: `scripts/check-retro-pick.py` and the tally in the retro.").

Commit: see the sha in the report (4 files only; no push).

Could not do: leave loop_checklists.py with no new problem (see above).

Next: the QA revert table on this green commit, started by the facilitator seating the QA reviewer, before the refactor (D308).

## Green fix

Facilitator decision: keep the template's evidence. checklists/done-retro.md line 12 now reads "Evidence: `scripts/check-retro-pick.py` and the tally in the retro. Card: #23".

- `python -m unittest tests.test_retro_pick_466`: 11:00:21Z to 11:00:23Z, 13 tests OK.
- `python ~/mob-crosscli/loop_checklists.py ~/projects/wt-466/checklists`: 11:00:23Z to 11:00:24Z, only the 5 older decider.md problems (no done-retro.md line).
- Commit: d0451072dfb289e02f7c8f1743139b816e1535d3 (only checklists/done-retro.md; no push).

Next: the QA revert table on the green fix commit, started by the facilitator seating the QA reviewer, before the refactor (D308).

## Refactor (ctx-466f)

Seat: developer (refactor), claude sonnet, claude-sonnet-5-5, ctx-466f, fresh. Worktree ~/projects/wt-466, branch card-466, from 056c056. Only scripts/check-retro-pick.py changed.

What changed (names and structure only): check_retro was split into section_body (the lines of the section), line_holding (the line holding a character position of the joined text), decider_in_index (the INDEX.md lookup) and check_none_pick (the no-Decider branch); the heading line number is named once (heading_line). The module docstring, constants, regexes, error texts, exit codes and the import-by-path reuse of check-retro-followups.py are unchanged. Nothing else was worth changing (the module docstring already existed and is the argparse help text).

Method: the original script was copied to a temp folder (orig) and the refactor to a second one (new), each with scripts/check-retro-followups.py, docs/decisions/INDEX.md and a copy of docs/retros. Each fixture was run from inside its folder; stdout, stderr and exit code were saved and compared with cmp and diff -r. The module constants and compiled regexes (pattern and flags) were also compared. One slip was caught on the way: in the first attempt a "\n" in the join was written as a real newline (a SyntaxError in every run, 27 of 27 differing); it was fixed and the whole set rerun.

| fixture | exit code | identical |
|---|---|---|
| f01 passing pick | 0 | yes |
| f02 no D number | 1 | yes |
| f03 D number, no tally | 1 | yes |
| f04 tally 4 of 3 (n > m) | 1 | yes |
| f05 no section | 1 | yes |
| f06 reasoned none | 0 | yes |
| f07 bare none | 1 | yes |
| f08 unknown Decider D999 | 1 | yes |
| f09 2-word none | 1 | yes |
| f10 adopted-as after an earlier Decider mention | 0 | yes |
| f11 Decider on a second body line, 9 of 10 | 0 | yes |
| f12 Decider on a second body line, no tally | 1 | yes |
| f13 Decider only in a later section | 1 | yes |
| f14 CRLF file | 0 | yes |
| f15 D29 (prefix of a listed number) | 0 | yes |
| f16 upper-case ADOPTED AS, tally without a count | 1 | yes |
| f17 lower-case heading, tab-separated none reason | 0 | yes |
| f18 tally 0 of 0 | 0 | yes |
| f19 empty file | 1 | yes |
| real docs/retros, no argument | 0 | yes |
| --help | 0 | yes |
| unknown option --bogus | 2 | yes |
| --root of a folder that does not exist | 0 | yes |
| several files in one call | 1 | yes |
| --root with no INDEX.md (f01 pass) | 1 | yes |
| --root with no INDEX.md (f02) | 1 | yes |
| a file that does not exist (uncaught FileNotFoundError) | 1 | yes for stdout, exit code and the error line; the traceback frames differ only in the script path and the line numbers (109/102/51 became 129/122/88), as any edit to the file must |

27 runs: 26 byte for byte identical, 1 identical apart from the file path and line numbers inside a Python traceback.

Runs (times from date -u, 2026-11-28):
- 11:54:37Z to 11:54:41Z: python -m unittest tests.test_retro_pick_466: 22 tests, OK.
- 11:54:41Z to 11:54:44Z: python -m unittest tests.test_retro_followups_463: 18 tests, OK.
- 11:54:44Z: python scripts/check-retro-pick.py: exit 0.
- 11:55:10Z: git -C ~/projects/wt-466 status --short: empty.

Commit: c346ef9 on card-466 (local only, only scripts/check-retro-pick.py, no push).

Next: the product manager's sign-off on a committed bundle, started by the facilitator after the coach's verdict (D308, AC-099).
