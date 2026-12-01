# Card 548 AC-349 no extra refactor

492ad95 is the green for Muse coach start via `muse.cmd` and for coach outcome rows. No extra refactor of `resolve_muse_executable`, `append_coach_outcome_row`, `run_fallback`, or `scripts/check-seat-launch.py`: they are the minimum that makes the new tests pass.

Live at the GREEN wake (line 392, 2026-12-01T02:10:00Z): fallback coach ran on cursor (default), 124.4s, outcome success. Claude copy ff87a5fa was blocked and stopped by id. Verdict `COACH VERDICT WARN fac-1750-ac349 open-FAILs=none`. AC-348 and AC-349 resolved. Open WARNs AC-350 (status-files) and AC-351 (red-before-green).

Muse was not first in LRU this wake (cursor last-used 2026-11-30T17:55, muse/codex 01:53:22Z). Live proof remains `Popen([resolved, "--version"])` rc 0 and the TDD tests. The next wake that picks muse is the production retest of `resolve_muse_executable`.

Push of 492ad95 through Git Bash `.mob/records/push/push_main.sh` followed that verdict (rc 0, 99s, origin/main = 492ad95).

The new tests were not weakened. No production files were edited after 492ad95.
