# Card 556 AC-344 RED: pre-push requires a coach verdict

Watched 2026-11-30T23:47Z UTC on parent f568e37.

```
python -m unittest tests.test_cycle_line_guard.PrePushCallsTheGuard -v
```

1 test, 1 FAIL, 0.001 s. AssertionError: `'--require-verdict' not found` in `.githooks/pre-push`. That is the right reason: the hook saves the cycle-line result but does not require state.json to cover HEAD.

Given/When/Then is on the test. Criterion: a push is refused while state.json trails the HEAD cycle line.

Next: green adds `--require-verdict` to both python3 and python branches of `.githooks/pre-push`, started by the facilitator after this line's wake.
