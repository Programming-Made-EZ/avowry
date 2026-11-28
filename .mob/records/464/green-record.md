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

## Refactor (ctx-464f)

Commit 6e38f7f on card-464 (local only; scripts/check-retro-pushed.py only; tests, other files and the import-by-path reuse untouched).

What changed: check_retro was split into three small functions (path_in_repository, newest_commit, require_remote_ref) with the same git calls in the same order; the three duplicated print lines now go through one report(path, commit, message, ok) helper (stdout when ok, stderr otherwise); the literals "origin" and "-" are named REMOTE_NAME and NO_COMMIT; the 0/1 ancestry branches were merged into one test. The word "fetch" does not appear; nothing pushes or touches the network.

Comparison (original copied to a temp folder before any edit; both run on the same temporary fixtures, bare origin by file path; stdout, stderr and exit code compared byte for byte):

| Fixture | Exit | Identical |
|---|---|---|
| pushed | 0 | yes |
| unpushed | 1 | yes |
| edited-after-push | 1 | yes |
| no-origin | 1 | yes |
| no-origin-main-ref | 1 | yes |
| retro-no-commit | 1 | yes |
| path-outside-repo | 1 | yes |
| origin-main-is-blob | 1 | yes |
| multi-mixed | 1 | yes |
| relative-path-arg-cwd-root | 0 | yes |
| no-args-dated-undated | 1 | yes |
| no-args-no-retros | 0 | yes |
| help | 0 | yes |
| bad-option | 2 | yes |
| git-missing | 1 | yes |
| nonexistent-root | 1 | yes |

16 of 16 identical (including --help, a bad option, git missing via an empty PATH, a missing root, and the no-argument mode with dated, name-dated, Date:-line and undated retros).

Runs (times from date -u): python -m unittest tests.test_retro_pushed_464 on the refactored file, 2026-11-28T15:09:26Z to 15:10:00Z, 21 tests OK. Fixture comparison finished before the commit at 2026-11-28T15:10:46Z.

Next: the QA re-run of the caught mutations on this refactor commit, started by the facilitator after the coach's verdict (D310 (b)).

### Correction (AC-150)

- The commit 6e38f7f is stamped 2026-11-28T15:10:30Z (git log). The 15:10:46Z in the section above was a `date -u` read taken after the commit, and the words "finished before the commit at 15:10:46Z" were wrong.
- No finish time of the comparison run was recorded by `date -u`. The only evidence is the file time of its output file in the temp folder (result.txt, last written 07:10:25 -0800, which is 15:10:25Z), so the comparison finished at about 15:10:25Z, five seconds before the commit. It started from the harness written at 15:10:05Z.
- Byte check: the refactored file the comparison ran (temp copy new/scripts/check-retro-pushed.py) was read as bytes and compared with `git show 6e38f7f:scripts/check-retro-pushed.py`: identical (4300 bytes each). Run at 2026-11-28T15:13:07Z from `date -u`.

Seat note (coach WARN AC-151; written 2026-11-28T15:15:19Z from date -u): the AC-150 correction above was written by the developer seat ctx-464f, resumed by the facilitator's message after the coach's 15:12Z verdict, for 18.7 s (the agent harness's duration). No seat-use row was logged when it ran; a launch and outcome pair for it was logged at 2026-11-28T15:15:19Z, after the fact, and says so.
