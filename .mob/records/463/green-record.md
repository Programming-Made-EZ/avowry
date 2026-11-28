## Green (ctx-463g)

Seat: claude sonnet (claude-sonnet-5-5), fresh, developer, worktree ~/projects/wt-463, branch card-463. No test changed; no commit.

Diff summary:
- scripts/check-retro-followups.py (new, LF): args are retro paths (checked whatever their date); `--root <dir>` (default the repository root) with no path scans `<root>/docs/retros/*.md` and checks only retros dated >= 2026-11-27 (a `Date:` line wins, else the file-name date). The section is the level-2 "Named limits and follow-ups" heading to the next level 1 or 2 heading; only bullet lines count. A bullet passes with `#\d+` or `none:` plus a reason of 3 or more words; findings print to stderr as `<file>:<line>: <reason>` (missing section: line 1; empty section: the heading line; bare or short none; neither). Exit 0 or 1.
- checklists/done-retro.md: one line added at the end, in the file's format: `- Every retro follow-up is a #id or none: <reason>. Evidence: `scripts/check-retro-followups.py`. Card: #463`.
- Not touched: scripts/mob_process.py, hooks, retros, tests, mob-defaults.

Run lines (read from `date -u` at 2026-11-28T07:52:58Z, after the runs):
- `python -m unittest tests.test_retro_followups_463`: Ran 10 tests in 1.380s, OK.
- `python scripts/check-retro-followups.py`: exit 0 on the real folder (card 201 and card 462 retros pass unchanged).
- `python -m unittest tests.test_mob_process`: Ran 86 tests in 106.453s, OK.
- `python ~/mob-crosscli/loop_checklists.py ~/projects/wt-463/checklists`: the same 5 older decider.md findings as the red's baseline; none from done-retro.md.
- CR count in the two changed files: 0 (LF).
