# The coach wake falls back to a least-recently-used non-Claude service under a hard timeout and never blocks

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/coach/launcher/wake-coach.ps1`, a new `scripts/coach/coach_fallback.py` that holds the logic, tests under `tests/`)
- **Source:** the product owner's requirement in the 2026-11-29 21:22 PT inbox entry ("root causes should be identified and fixed"), with D330 (b) ("the coach may use a smaller Claude model, and another service while Claude is out") and Dispatch's diagnosis in that entry: the launcher was Claude-only; the 20:08 PT in-place patch (.mob/records/process/coach-launcher/violation-2026-11-29-2008.md) tried claude-sonnet-5-5, which the account-wide 5-hour limit also blocks, then ran `muse exec` synchronously with no approval mode or timeout, which hung on a human approval. The launcher is now versioned (scripts/coach/launcher/).
- **Depends on:** none
- **Story:** As Riley, I want the coach's wake to reach a working coach on another service when Claude is out, within a fixed time, so that the line is never stopped by one provider's limit and every cycle is still audited.
- **Consumer value:** Each cycle gets an audit even through a Claude limit, and a wake never hangs: it ends with a verdict or with a stated reason within the timeout.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [O] a 5-hour limit goes straight to the least-recently-used non-Claude coach**
     - **Given** a Claude launch whose output says "hit your 5-hour limit", probe rows where codex, grok and agy are ok, and launch rows where codex was used least recently
     - **When** the wake runs
     - **Then** it does not try claude-sonnet-5-5, it picks with the picker excluding claude, qwen and the facilitator's current service (no --write rule), launches codex with the read-only coach invocation under a hard timeout, writes a seat-use launch row with role "coach", and latest.md names the service and model.
  2. **Scenario: [B] a model-specific limit tries the smaller Claude model first**
     - **Given** an Opus launch whose output names a model-specific limit (not the 5-hour limit)
     - **When** the wake runs
     - **Then** it tries claude-sonnet-5-5 before any other service, and stops each blocked Claude copy by its PID.
  3. **Scenario: [E] a hang or no candidate ends with a reason, never a block**
     - **Given** a non-Claude coach process that never returns, and separately no eligible service at all
     - **When** the wake runs
     - **Then** the hung process tree is stopped by its PID at the timeout, the wake exits 3 with the reason ("not a FAIL"), findings a sandboxed coach wrote to inbox-pending.md are appended to the inbox by the unsandboxed wrapper and checked with inbox_open.py, and nothing waits past the timeout.
- **Not in this card:** the Muse sandbox launch flags and git environment for writing seats (card 285); the coach's charter and checks (COACH-BRIEF.md); mob-defaults.
