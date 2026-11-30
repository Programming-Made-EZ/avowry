# Card 556 AC-344 GREEN: pre-push requires a coach verdict

Watched 2026-11-30T23:53Z UTC on parent f28503f (RED, origin/main, push rc 0 after line 384's verdict).

```
python -m unittest tests.test_cycle_line_guard.PrePushCallsTheGuard tests.test_card_record_home_paths.PrePushCallsTheScanner -v
```

2 tests OK, 0.001 s. `.githooks/pre-push` now passes `--require-verdict` on both the python3 and python branches.

Live check after the RED verdict: `python scripts/check-cycle-line.py --repo . --require-verdict` printed `HEAD f28503f is on cycles.jsonl line 384; coach verdict covers line 384` (exit 0). That is the refusal's complement: a trailing state.json fails in the unit tests (`test_require_verdict_fails_when_line_unaudited`).

Next: cycle line, wake, then push. No other loop until that verdict.
