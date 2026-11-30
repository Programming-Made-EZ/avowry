# Card 548 slice

- Scope: new `scripts/coach/coach_fallback.py` (the fallback logic, testable), wiring in `scripts/coach/launcher/wake-coach.ps1` (on a Claude limit/block or no Claude session, run the fallback and never hang), tests in `tests/test_coach_fallback.py`. Installed by the existing `scripts/coach/install_coach.py`. Nothing else.
- Contract (from the 2026-11-29 21:22 PT exact fix, part C/D, and the card):
  - `classify_claude_output(text)`: "5-hour limit" / "weekly limit" (account-wide) -> straight to fallback, never sonnet; a model-specific limit -> try `claude-sonnet-5-5` first; no limit text -> no fallback step.
  - Pick: least-recently-used eligible non-Claude service from the newest probe rows and `seat-use.jsonl` launch rows, excluding claude, qwen and the facilitator's current service, with NO --write rule (codex eligible). Ties: fewest launches, then name.
  - Launch (hard timeout, tree stopped by its own PID at the timeout): muse sandboxed with `--approval-mode never --disable-request-user-input --trust-workspace`; codex read-only sandbox; cursor via cursor_reply ask mode. A service with no read-tool launcher is skipped, not launched.
  - A seat-use launch row with role "coach" is written for the launched service; the run's report names the service and model.
  - Never block: a hung candidate is stopped at the timeout and the next candidate tried; no candidate at all -> exit 3 with the reason ("not a FAIL"). Findings a sandboxed coach wrote to `inbox-pending.md` in the coach folder are appended to the inbox by the unsandboxed wrapper.
- Criteria (card): 1 account-wide limit goes straight to the LRU non-Claude coach; 2 model-specific limit tries sonnet first and stops blocked copies by PID; 3 a hang or no candidate ends with a reason within the timeout, inbox-pending flushed.
