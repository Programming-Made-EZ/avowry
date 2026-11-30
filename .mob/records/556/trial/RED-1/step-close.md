# RED-1 step close (criterion 1)

- **Seats:** muse navigator (ctx-556-RED-1-muse), grok driver (ctx-556-RED-1-grok), cursor QA observer (ctx-556-RED-1-cursor), codex product-manager observer (ctx-556-RED-1-codex); probe 2026-11-30T17:40:04Z.
- **Wall-clock (runs.txt):** navigator 192s, driver 112s, observer1 43s, observer2 21s.
- **Verdicts:** cursor ACCEPT (schema rejection is the intended RED reason); codex ACCEPT (pins criterion 1 through the public check).
- **Orphan note:** launch rows had no outcome rows because the Claude facilitator hit the weekly limit at 09:49 PT mid-commit; outputs were already in `.mob/records/556/trial/RED-1/` and the red test was staged. Root cause: provider limit, not seat failure. Closed by cursor facilitator Dispatch 09:55 PT one-shot.