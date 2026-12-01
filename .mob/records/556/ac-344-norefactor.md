# Card 556 AC-344 no extra refactor

f72b834 is the green for `--require-verdict` on both pre-push Python branches. No extra refactor of that hook or of `scripts/check-cycle-line.py`: they are the minimum that makes the AC-344 tests pass.

Live after line 385's verdict (2026-11-30T23:56:01Z FAIL AC-343, AC-344, AC-345):
- `python scripts/check-cycle-line.py --repo . --require-verdict` printed `HEAD f72b834 is on cycles.jsonl line 385; coach verdict covers line 385` (exit 0).
- Push of f72b834 through Git Bash `.mob/records/push/push_main.sh` started 2026-11-30T23:57:53Z and ended rc 0 at 2026-11-30T23:59:29Z (96 s, range f28503f..f72b834). That push is after the verdict.
- Unit test `CoachVerdictRequired.test_require_verdict_fails_when_line_unaudited` still fails a trailing state.json (1 test OK).

The 15:56 PT audit treated a false wake premise as a push-before-verdict FAIL: `scripts/coach/coach_fallback.py` wrote `HEAD = origin/main = f72b834` into wake-message.txt while origin/main was still f28503f. The remaining repair is a new criterion (the wake brief reports HEAD and origin/main from separate `git rev-parse` results and never claims they are equal unless both match), not a refactor of f72b834.

No files were edited during the line-385 wake.
