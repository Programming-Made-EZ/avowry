# The pre-push process check refuses a seat launch that skipped the least-recently-used eligible service without a recorded override

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/seat_picker.py` new, `scripts/mob_process.py`, tests under `tests/`)
- **Source:** Decider D322 (the product owner's 02:45 PT entry of 2026-11-29): every seat goes to the least recently launched service eligible for it (newest probe OK at launch, able to do the seat's work; codex not in write seats until card 305), ties by fewest launches; any other choice is an override whose launch row's declared_reason starts with "override:". D164's check runs only in the facilitator.py runner and decider.py and guards Claude seats only, so hand launches drifted (since 2026-11-28: agy 101, claude 60, qwen 19, no other model). The interim picker is .mob/records/process/seat-picker/lru_pick.py. The launcher-side refusal in seat_log.py belongs to mob-defaults and waits for Dispatch's OK; this card enforces the rule inside avowry at the pre-push check.
- **Depends on:** 536
- **Story:** As Riley, I want every seat launch checked against the least-recently-used eligible service, so that token usage spreads evenly across the subscribed models, as the product owner directed, without relying on the facilitator's judgment.
- **Consumer value:** Usage spreads across every model with quota, and a launch that skips the rule without a reason stops the push instead of going unnoticed.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [O] the picker names the seat's service**
     - **Given** probe rows and launch rows in temporary files, with two services never launched, one launched an hour ago and one out of quota
     - **When** `python scripts/seat_picker.py --seats 3` runs, and again with `--write` when one never-launched service is codex
     - **Then** it prints the eligible services oldest first (never launched first, ties by fewest launches, then name; services launched in one probe batch count as a tie) and a PICK line, leaves out the out-of-quota service with its reason, and with `--write` leaves out codex with "no write seats until card 305".
  2. **Scenario: [B] an off-picker launch without an override is refused**
     - **Given** a temporary repository whose seat-use.jsonl has a launch row after the D322 cut-over on a service the picker would not have named from the probe that row cites and the launches before it, and another on the named service
     - **When** `python scripts/mob_process.py check` runs
     - **Then** it prints one line naming the first launch (card, role, context, service, the service the picker names) and exits 1, and says nothing about the second; launch rows before the cut-over are not judged.
  3. **Scenario: [E] a recorded override passes and an empty one does not**
     - **Given** the off-picker launch's declared_reason starting with "override: " followed by a reason, and a third launch whose reason is exactly "override:"
     - **When** the check runs
     - **Then** the first is accepted, the third is refused as an override without a reason, and a launch row citing no readable probe is refused as unjudgeable.
- **Not in this card:** seat_log.py's own refusal at launch (mob-defaults, waits for Dispatch's OK); which roles a service may take beyond the write rule; card 305.
