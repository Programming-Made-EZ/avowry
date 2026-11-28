<!-- claude-sonnet-5-5, ctx-464rd; time read from `date -u`: 2026-11-28T16:27:53Z (read when I started, not when this file was saved) -->

# Card 464 retro voice: developer (green, refactor)

## 1. What held and what failed

Held:
- Green was small and stayed on local git. green-record.md shows only `git log -n 1`, `git remote`, `rev-parse --verify --quiet` and `merge-base --is-ancestor`, with no fetch, ls-remote or gh. Test `test_git_commands_run_by_the_checker_include_no_fetch_or_ls_remote` pins that.
- The refactor was behaviour-preserving by evidence. green-record.md, "Refactor (ctx-464f)": the original was copied aside, and 16 of 16 fixtures were byte-identical in stdout, stderr and exit code. The QA re-run of the caught mutations on the refactor commit then confirmed it from outside.
- The gate (gate.md) was GREEN. The 15 Python failures match card 466's gate by name, and the 5 decider.md loop_checklists problems are the old baseline.

Failed or was weak:
- Surviving mutants. review.md lists M05, M10 to M12, M18 and M23 as passing all tests. signoff.md accepts four of them as named limits, so the tests do not pin the "git log failed" or "merge-base returned 128" paths. My sixth reason, "cannot compare with refs/remotes/origin/main", is exactly the one M18 shows untested at green time. Only Amendment 1 and boundary B1 later covered it.
- My own timestamp error. Per the AC-150 correction in green-record.md, I wrote "finished before the commit at 15:10:46Z". That was a `date -u` read taken after the commit (stamped 15:10:30Z). I had no `date -u` read at the end of the comparison run, so I had to repair the claim from a file time.
- The facilitator's unquoted heredoc nearly ran `git push origin main` (ac-139-repair.md). The pre-push hook happened to refuse it, because MOB.md was stale. That was luck, not a control.
- gate.md notes that no-argument mode prints absolute paths holding the account's home folder. I built that output, and the card did not ask for ~ display.

## 2. One process improvement

Before refactoring, the developer runs the survivors of the QA table and the green's own "extra" behaviours against the tests. For every branch green added beyond the design (here the sixth reason), either a test goes in at green, or the record says "untested, by choice".

Outcome it should improve: the refactor and the QA table should not be the first place a green-only branch is found to be unpinned.

How it would be observed: on the next similar card, the revert table's passed-all rows (survivors) are each already named in green-record.md under "Not done / notes" before QA runs. Review.md would then list no survivor that green did not already name. If review finds survivors green never mentioned, the practice did not work.

## 3. Follow-ups my role sees

- Pin the exit-128 and git-log-failure paths (M05, M10, M11, M12, M18) with tests: new card.
- Print repository-relative or ~-shortened paths in no-argument mode, so the home folder is not shown: new card.
- Record a `date -u` read at the end of any comparison run, not only the start: none: a one-line habit, now written in the AC-150 correction.
- Keep unquoted heredocs out of record writing: none: AC-139 repair already put the rule in cycle-start.md and STARTUP.md.

## 4. Keep or drop

Keep. The role produced a byte-identical refactor with evidence a reviewer could re-run, and its mistakes (the AC-150 timestamp, an untested extra branch) were caught by other seats. A fresh context per step (ctx-464g, then ctx-464f) kept the refactor honest, because it compared against a copy and not against memory.
