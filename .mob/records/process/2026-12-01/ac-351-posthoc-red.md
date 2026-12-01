# AC-351 post-hoc RED on parent 7e914a2

Coach WARN AC-351: 492ad95 added `tests/test_seat_launch_guard.py` and the three Muse/outcome tests with no prior RED commit.

Post-hoc run of those tests against parent production files (7e914a2 `scripts/coach/coach_fallback.py`; `scripts/check-seat-launch.py` absent). Paths scrubbed (`<temp>`).

Seat-launch guard (script absent):

    FileNotFoundError: [Errno 2] No such file or directory: 'scripts/check-seat-launch.py'

Muse/outcome tests (`python -m unittest` the three new CoachFallbackTests on parent `coach_fallback.py`): 3 FAIL, 0.038s.

    test_muse_argv_uses_cmd_wrapper_not_bare_name ... FAIL
    AssertionError: '<temp>/Programs/muse/muse.cmd' != 'muse'

    test_muse_argv_prefers_MUSE_CMD ... FAIL
    AssertionError: '<temp>/muse-custom.cmd' != 'muse'

    test_run_fallback_writes_outcome_when_muse_cannot_start ... FAIL
    AssertionError: ('muse', 'outcome', 'failed') not found in {('codex', None, 'launched'), ('muse', None, 'launched')}

Restore: `git checkout HEAD -- scripts/coach/coach_fallback.py scripts/check-seat-launch.py`. Re-run of the six tests: 6 OK.
