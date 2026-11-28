# Card 464 green record (developer, claude-sonnet-5-5, ctx-464g, fresh)

Commit: 0bd0add66e92f9541336a36ebea3688589383744 on card-464 (scripts/check-retro-pushed.py and checklists/done-retro.md only; local, not pushed). Message as instructed, no Co-Authored-By trailer.

## Runs (times from date -u)

- 2026-11-28T14:33:55Z to 14:34:23Z: `python -m unittest tests.test_retro_pushed_464`: Ran 18 tests, OK.
- 2026-11-28T14:34:26Z to 14:36:08Z: `python -m unittest tests.test_retro_followups_463 tests.test_retro_pick_466 tests.test_mob_process`: Ran 126 tests, OK (as before).
- 2026-11-28T14:36:08Z: `python ~/mob-crosscli/loop_checklists.py ~/projects/wt-464/checklists`: exit 1, the same 5 older decider.md problems, none new, none about done-retro.md.
- 2026-11-28T14:36:08Z: `python scripts/check-retro-pushed.py` on the worktree: exit 1 (push hold; expected). Four stderr lines, paths shown with ~ for the home folder:
  - ~/projects/wt-464/docs/retros/card-201-2026-11-27.md:ca6b7eb4dcadc2c3a7e1f367d74f348b7db975a4: not reachable from origin/main
  - ~/projects/wt-464/docs/retros/card-462-2026-11-28.md:f8a3289c502c1d6f0389991933793a162aa51e9a: not reachable from origin/main
  - ~/projects/wt-464/docs/retros/card-463-2026-11-28.md:f8a3289c502c1d6f0389991933793a162aa51e9a: not reachable from origin/main
  - ~/projects/wt-464/docs/retros/card-466-2026-11-28.md:34d8a297420256fc4caeb5e1eb0e79f136443fe2: not reachable from origin/main

## What was built

scripts/check-retro-pushed.py imports scripts/check-retro-followups.py by path (the check-retro-pick.py pattern; that file unchanged), reads only local git (`git -C <root> log -n 1 --format=%H -- <relpath>`, `git remote`, `git rev-parse --verify --quiet refs/remotes/origin/main`, `git merge-base --is-ancestor`). The word "fetch" appears nowhere in it; no ls-remote, no gh. Output lines follow Note 1 (pushed on stdout; not-reachable and cannot-tell on stderr; `-` commit for git missing, path outside, no commit yet). Check order: path outside, commit lookup (git missing or no commit), no origin remote, no ref, ancestry. One extra reason beyond the design's five: "cannot compare with refs/remotes/origin/main" when merge-base exits other than 0 or 1 (still exit 1, never 0).

## Not done / notes

- Nothing skipped. The commit's pre-commit hook printed archive and decision-index output and passed (decision index: 302 records, passed).
- No push, no fetch, no network, no gh was run.

Next: the QA revert table on this green commit, started by the facilitator seating the QA reviewer after the coach's verdict, before the refactor (D308, D310).
