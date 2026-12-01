# AC-354 GREEN: process start after launch-row commit

Command at HEAD 044ad30 (tests unchanged from RED 1adb335; `git diff 1adb335 -- tests/test_seat_started_after_launch_commit.py` empty):

    python -m unittest tests.test_seat_started_after_launch_commit -v

    test_accepts_not_started_when_launch_row_ts_precedes_commit ... ok
    test_accepts_process_start_after_launch_row_commit ... ok
    test_refuses_missing_launch_row_on_head ... ok
    test_refuses_process_start_before_launch_row_commit ... ok
    Ran 4 tests in 3.744s
    OK

Live on the four BLUE-1 contexts (no `--started-at`; no process has started):

    python scripts/check-seat-started-after-launch-commit.py --context ctx-556-BLUE-1-grok
    not started ctx-556-BLUE-1-grok
    (same for ctx-556-BLUE-1-copilot, ctx-556-BLUE-1-codex, ctx-556-BLUE-1-cursor)

`python scripts/check-red-before-green.py --sha 1adb335` and `--sha 044ad30` both exit 0.
