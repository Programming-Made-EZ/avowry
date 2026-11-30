# Loop stall root cause (2026-11-30, product owner 01:15 PT entry)

## What stalled

From 2026-11-30T07:03:55Z (11:03 PM PT) to this facilitator launch, the Claude facilitator (0b5bad5d) and the coach (f8c8520e) stayed idle on a `needsAsk`: re-run Decider D332 without qwen, or grant a dated exception for card 551 only. Six commits on main (052144b through 5c11396) were not pushed because the pre-push retro audit refused card 536's retro until card 551 landed.

## Root cause

The facilitator treated a reversible process choice as a hard stop and waited for a human reply. Standing rule [root-cause-not-stop] and the product owner's 20:59 / 01:15 rulings require a logged root cause, a fix attempt, and no idle wait when a path exists.

Secondary causes named in evidence:

- `CURSOR_AGENT=1` in the Cursor session made `cursor_reply.py` treat `"1"` as the agent path (AC-329); cursor retro voices refused.
- D332's first run voided on low memory because qwen's local model loaded beside four cloud voters and three Claude sessions (AC-331); the facilitator prepared a qwen-free re-run but did not execute it without an explicit OK.

## Fix (never sit blocked)

1. Documented here and in the handoff; inbox 01:15 gets a PROGRESS line at commit time.
2. Cursor launcher: mob-crosscli ignores non-file `CURSOR_AGENT` (test-first).
3. Card 551 lands now (retro audit maximum counts board cards) so pushes resume without waiting on D332.
4. Facilitator rotation on cursor per D330 (a) (`PICK cursor`, this session).
5. Coach launcher remains versioned (b1b379a); Muse read-only sandbox git env in mob-crosscli for probes and Decider seats; writing seats stay unsandboxed until card 285.