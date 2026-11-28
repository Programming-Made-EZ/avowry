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

## Refactor (ctx-463f)

Seat: claude sonnet (claude-sonnet-5-5), fresh, developer, worktree ~/projects/wt-463, branch card-463. Only scripts/check-retro-followups.py changed (LF kept); no test, no checklist, no commit.

Diff summary (behaviour-preserving):
- Named constants: CUTOFF_DATE (was FIRST_CHECKED_DATE), SECTION_TITLE (the heading regex and the missing-section message now both come from it), SECTION_END (was END_HEADING), and the four message strings MISSING_SECTION, EMPTY_SECTION, SHORT_NONE, NO_ID_OR_NONE. CARD_ID, REASONED_NONE, ANY_NONE, DATE_LINE, NAME_DATE keep their patterns, now grouped and commented by role.
- retro_date: the Date: line, else the file-name date, as one `or` expression.
- check_retro split: section_bullets (bullets between the heading and the next level 1 or 2 heading) and bullet_problem (reason or None). The empty-section finding is now an early return.
- main: the folder scan moved to default_retros(root); path choice is one conditional.
- A bullet with both a #id and a bare none still passes (checked: "- both #5 and none").

Before/after run lines (read from `date -u`: before 2026-11-28T08:46:35Z, after 2026-11-28T08:47:22Z):
- before: `python -m unittest tests.test_retro_followups_463`: Ran 10 tests, OK; `python scripts/check-retro-followups.py`: exit 0.
- after: same two commands: Ran 10 tests, OK; exit 0.
- Old (beaacbd copy in a scratch folder outside the repository) vs new on five fixture retros (mixed good/bad bullets, prose-only section, no section, short/bare none with `*` and indented bullets, CRLF with a lower-case heading and a later level-1 heading) plus a `--root` scan of two retros: stdout, stderr and exit code byte-identical (cmp) in all six runs.
