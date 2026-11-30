# Muse facilitator quota exhausted (2026-11-30 11:22 PT)

- Seat: ctx-fac-muse-20261130-1100, launched 2026-11-30T18:59:32Z (Dispatch 11:00 PT one-shot, picker PICK muse).
- Outcome: quota_exhausted, duration 1348 s (ended about 19:22Z / 11:22 PT). Dispatch recorded HTTP 429, subscription quota exhausted, reset 12:09 PT.
- What landed before the 429: card 548 RED 323180f, GREEN 6d55993, fixes 2f6291a, d3a7a46, 433be73; card 556 RED-2/RED-3 d404789; MOB regen a41edf3. No new handoff line and no outcome row (this file and the seat-use outcome close that).
- Root cause: Muse's weekly window ran out mid-session. The 11:00 launch cited a 18:58Z probe that still showed muse ok; there was no remaining-budget check after that probe, and the session kept writing until the provider 429. The fallback coach had already run (codex, fallback-last.txt, COACH VERDICT FAIL AC-334..AC-338) and latest.md was not applied because the read-only coach cannot write the coach folder; the unsandboxed wrapper saved the reply verbatim and stopped.
- Fix attempt: Dispatch rotated the facilitator to grok (D322/D330(a), picker PICK grok on the 19:56:34Z probe with claude/qwen/agy/codex excluded). This session records the Muse outcome, applies the fallback audit outputs, and continues 548 (review, sign-off, Done) without waiting on Claude or on Muse's reset.
- Probe at 19:56:34Z: muse reported available again (workspace-root evidence rewritten to C:/Users/<user>/ before hashing). Cursor stalled; claude weekly limit; copilot quota.
