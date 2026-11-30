# A stop-the-line card's trail names the card it interrupted, and the order rule then compares its evidence with the record before that card

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/mob_process.py` check_records and previous_record, tests under `tests/`)
- **Source:** Decider D333 (2026-11-30; Discussion #555): card 551, a stop-the-line repair that ran while card 536 was open, cannot pass the order rule ("evidence predates Card 536's record") with an honest trail (.mob/records/551/trail-order-conflict.md; the draft trail .mob/records/551/trail-draft.json). Feature: the pre-push process check. Epic: push on commit (D328, named here until their Tracker issues exist).
- **Depends on:** none
- **Story:** As Riley, I want a stop-the-line card's trail to name the open card it interrupted, so that its honest evidence passes the order rule while every other card is still held to one card at a time.
- **Consumer value:** An urgent repair made while another card is open can be closed with a true trail, and the one-card-at-a-time rule keeps holding for everything else.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [O] an interrupting card passes**
     - **Given** card 551's draft trail with "interrupts": 536, card 536's trail committed after 551's evidence, and card 467's record before 536's
     - **When** `scripts/mob_process.py check` runs
     - **Then** it prints no "predates" line for card 551, because its evidence is compared with card 467's record.
  2. **Scenario: [B] without the field, today's rule holds**
     - **Given** the same trail without "interrupts"
     - **When** the check runs
     - **Then** it prints "Card 551 evidence <sha> predates Card 536's record" exactly as today, and every existing order-rule test passes unchanged.
  3. **Scenario: [E] a false interrupts is refused**
     - **Given** "interrupts" naming a card with no trail record, or a card whose kickoff record is later than the interrupting card's issue was opened
     - **When** the check runs
     - **Then** it prints "Card NNN interrupts Card MMM, which has no record or was not open" and exits 1.
- **Not in this card:** the other trail rules; LEGACY.json.
