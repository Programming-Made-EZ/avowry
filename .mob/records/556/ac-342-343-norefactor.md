# Card 556 AC-342 / AC-343 no extra refactor

984995c is the green for the capture-boundary scrub and the cycle-line pre-push guard. No extra refactor of those scripts: they are the minimum that makes the 13 tests pass. The remaining AC-343/AC-344 work is a new criterion (pre-push must pass `--require-verdict` so a push cannot proceed while state.json trails the HEAD cycle line), not a refactor of 984995c.

Next: AC-344 RED for `--require-verdict` at pre-push, started by the facilitator after this line's wake.
