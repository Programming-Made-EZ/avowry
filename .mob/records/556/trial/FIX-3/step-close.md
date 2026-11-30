# FIX-3 step close (criterion 3)

- **Seats:** grok navigator (ctx-556-FIX-3-grok), muse driver (ctx-556-FIX-3-muse), agy QA observer (ctx-556-FIX-3-agy), codex product-manager observer (ctx-556-FIX-3-codex); probe 2026-11-30T22:44:43Z after coach verdict 22:39:21Z. Launch rows committed in 2e74751 before any seat started.
- **Picker:** driver `--write --exclude grok,claude,agy,qwen` PICK muse (developer is not the grok facilitator). Others `--exclude muse,claude,qwen` PICK grok,agy,codex.
- **Wall-clock (runs.txt):** navigator 179s, driver 204s, observer1 200s, observer2 40s.
- **Verdicts:** agy ACCEPT (least change for criterion 3); codex ACCEPT (both false-interrupt cases refused; other behaviour unchanged). No DENY.
- **Proof:** `python -m unittest tests.test_mob_process tests.test_mob_process_551_behaviour tests.test_mob_process_556` — driver 94 tests OK at 23:10:18Z; facilitator re-run on main 94 tests OK in 133 s.
- **Next:** BLUE-1 for criterion 1 through D335 four seats (launch rows first; developer is not the facilitator), then criterion 2 if still owed, then card 551 trail.
