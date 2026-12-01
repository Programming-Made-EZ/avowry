# Muse coach 429 treated as success (AC-352)

- **When:** wake of line 393 (04b0943) at 2026-12-01T02:15:15Z.
- **Start path:** Muse started. No FileNotFoundError. `resolve_muse_executable` live-retested: argv[0] is muse.cmd. Outcome duration 228.3s. AC-349 start-path is live.
- **Then:** Muse JSON stream echoed the wake brief (template `COACH VERDICT <PASS|WARN|FAIL>`) and ended `API error 429 ... Subscription quota exhausted ... resets at 2026-12-07T00:00:00Z`. `state.json` stayed at last_audited_line 392. `check-cycle-line.py --require-verdict` exits 1 for HEAD 04b0943.
- **Cause:** `coach_reply_usable` returned True on any `"COACH VERDICT"` substring, so a brief echo counted as an audit. `run_fallback` wrote outcome success and did not try the next LRU candidate.
- **RED:** `test_brief_echo_of_verdict_template_is_not_usable` and `test_muse_quota_stream_without_real_verdict_tries_next_candidate` FAIL on parent `coach_reply_usable` (`True is not false`; result service `muse` not `codex`).
- **Fix:** require a real `COACH VERDICT PASS|WARN|FAIL` after stripping the brief template; 429/quota without that verdict is unusable; try the next candidate.
