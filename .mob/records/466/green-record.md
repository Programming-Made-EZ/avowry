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
