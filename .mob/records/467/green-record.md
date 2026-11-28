# Card 467 green record (developer, claude-sonnet-5-5, ctx-467g, fresh; written 2026-11-28T18:02Z from date -u)

Worktree ~/projects/wt-467, branch card-467. Local commit only; no push, no fetch, no network; the script only runs `git -C <repo>` read commands (rev-parse, log, status, merge-base).

Commit sha: 8515fcfab9d068178befb03eb4e3197c3c5132e0 (two files: scripts/check-rerank-note.py new, 127 lines; docs/mob/STARTUP.md +1 line, the Note 1 bullet directly after the first bullet of section 5, no other line changed). Message as ordered, no Co-Authored-By trailer. The pre-commit hook ran and printed "decision index: 304 records across 5 areas, passed". tests/test_rerank_note_467.py was not changed.

## Runs (times from date -u)

- `python -m unittest tests.test_rerank_note_467`: 2026-11-28T17:56:01Z to 17:56:46Z: Ran 32 tests in 44.461s, OK (first run, no fix needed).
- `python -m unittest tests.test_mob_process tests.test_retro_pushed_464`: 17:56:50Z to 17:59:34Z: Ran 107 tests in 163.296s, OK (as before).
- `python ~/mob-crosscli/loop_checklists.py ~/projects/wt-467/checklists`: 17:59:34Z: exit 1, the same 5 older decider.md problems (check-decisions-index.py gate-script item; the four template-ruling items: voters are the declared roles, `<role> (<model>)` vote, probe evidence, tally groups by role).
- `python scripts/check-process-wiki.py`: 17:59:34Z: `process-wiki: OK (19 pages)`, exit 0.
- `python scripts/check-rerank-note.py --repo .` in the worktree (run 18:00:17Z to 18:00:57Z, about 40 s on this machine because of the many git calls): exit 0, line `.mob/records/rerank/2026-11-28-card-464-retro.md: committed in or after docs/retros/card-464-2026-11-28.md`. (This ran before the green commit; the worktree had the two files uncommitted, which the check does not look at. The same command had also been started inside the combined run and finished with the same behaviour.)

## D312 (a): branches in the script beyond the design's contract table and Note 1

Every table row and every Note 1 row is implemented with the exact lines. Branches beyond them:

1. Only `*.md` files directly inside docs/retros/ and .mob/records/rerank/ are scanned; other extensions and subdirectories are ignored. Untested, by choice (the design says `*.md`; no test places a non-.md file).
2. A missing docs/retros/ or missing .mob/records/rerank/ folder is treated as no files (gives the no-retro or no-note line). Tested (empty repository test; the no-note tests have no folder).
3. The scan root and the `git -C` root are the `rev-parse --show-toplevel` result, not the `--repo` string, so `--repo <subfolder>` scans from the repository root. Untested, by choice (the design names `--repo .` at the root; the paths in lines are relative to the root either way).
4. A `git` that cannot start (FileNotFoundError) in any later call also prints `git executable not found` (one shared wrapper). Tested only through the first call (rev-parse), by choice.
5. Retro tie (same newest commit): the first path in order is kept (min). Tested (three tie tests; design section 1).
6. With several notes, every note is checked for "not committed" before any ancestry check; then the first qualifying note in path order is named; if none qualifies, the "older than the retro" line names the first note in path order. The uncommitted-first order and the qualifying-note naming are tested (test_uncommitted_note_fails_even_when_a_committed_note_passes, test_one_older_and_one_newer_note_exits_0_naming_the_newer); naming the first of several older notes is untested, by choice (the card and design say only "a note"; the first-in-order rule is arbitrary and only fixes the output).
7. Output encoding of git is read as UTF-8; non-ASCII file names are untested, by choice.
8. A retro whose log is empty is skipped (a table row, tested); an empty repository (no commits) gives the no-retro line because no retro file exists, and no git log call is made. Tested.

## The six other-exit rows the red record marks untested (by choice)

All six are implemented as table lines and none can be provoked with a real git in a temporary repository:
1. rev-parse --show-toplevel, any other nonzero exit: `<repo>: cannot run git` (Note 1).
2. log -n 1 for a retro, 128 or other: `<retro>: cannot read commit log`.
3. status --porcelain for a note, 128 or other: `<note>: cannot check status`.
4. log -n 1 for a note, 128 or other: `<note>: cannot read commit log`.
5. merge-base --is-ancestor retro-versus-note, 128 or other: `<note>: cannot determine ancestry against <retro>`.
6. merge-base --is-ancestor between retro candidates, 128 or other: `<retro>: cannot determine ancestry`.

## What I could not do

Nothing in the task was left undone. The real-repository check takes about 40 s; the card sets no time limit, so I left the call count as the design has it (one log per retro file, one status and log per note).

Next: the QA revert table on this green commit, started by the facilitator seating the QA reviewer after the coach's verdict, before the refactor (D308, D310).
