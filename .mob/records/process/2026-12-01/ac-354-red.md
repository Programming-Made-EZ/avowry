# AC-354 RED: process start must follow the launch-row commit

Coach FAIL at cycle 398 (`2cf84c7`, 2026-12-01T02:50:00Z): it treated the four BLUE-1 launch-row `ts` values (`02:45:58Z`) as process starts, then compared them with the commit time (`02:46:30Z`).

Root cause: a launch row is written, then committed, then the process starts. The row `ts` always precedes the commit that first contains it. FIX-3 (`2e74751`) used the same order (rows `22:47:52Z`–`22:47:55Z`, commit `22:49:40Z`) and AC-334 closed on that commit as "before any seat ran". No BLUE-1 process was started: `git worktree list` has no `wt-556-blue1`, and there is no outcome row with a duration for `ctx-556-BLUE-1-*`.

The durable rule (CC-014): a process start timestamp, when one exists, must be strictly after the commit that first introduced that context's launch row. A missing start is "not started" and is accepted. The launch-row `ts` is write time, not process start.

`python -m unittest tests.test_seat_started_after_launch_commit -v` against parent `2cf84c7` (script absent):

    Ran 4 tests
    FAILED (errors=4)

Each test ERROR in setUp:

    FileNotFoundError: scripts/check-seat-started-after-launch-commit.py is missing

This commit is tests and this record only.
