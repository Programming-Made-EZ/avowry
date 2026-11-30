# Card 548 apply-no-rewind repair (2026-11-30 ~13:00 PT)

The 12:51 PT fallback wake re-applied the 12:18 PT audit (`last_audited_line` 365, HEAD `4a92de2`) on top of the live 12:36 PT audit (`last_audited_line` 367, HEAD `aba6e96`). Two causes:

1. `wake-message.txt` was frozen at "audit lines 359-365", so Codex re-emitted the 12:18 `latest.md` fence at the end of its reply.
2. `extract_fenced` last-match then wrote that older fence; `apply_fallback_outputs` had no monotonic guard.

Repair (this commit):

- `extract_fenced` ranks usable fences by `last_audited_line` / `Time` before position, so an older later fence cannot beat a newer earlier one.
- `apply_fallback_outputs` refuses to rewind `latest.md` or `state.json` when the incoming block names an earlier `last_audited_line` than the folder already has.
- `build_fallback_brief` writes `wake-message.txt` from live `state.json` + `cycles.jsonl` before each fallback launch, so the next wake asks for line 368 (`548-review`) instead of 359-365.

Live restore: `latest.md` and `state.json` were put back to the 12:36 PT audit (line 367) before this commit. Cycle 368 (`548-review`, `e136093`) remains unaudited until the next wake. `findings.json` was not rewritten.

Tests: `python -m unittest tests.test_coach_fallback` including `test_extract_prefers_newer_audited_line_over_later_older_fence`, `test_apply_does_not_rewind_last_audited_line`, and `test_build_fallback_brief_names_unaudited_cycles`.
