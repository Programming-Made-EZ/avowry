# The process check refuses a Done card whose red evidence is not an earlier commit than its green evidence

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/mob_process.py` check_records, tests under `tests/`)
- **Source:** card 551's retro (the product manager's and developer's voices, .mob/records/551/retro-voices/): card 551's fix and its first test landed in one commit with no red, and the coach caught it only afterwards (FAIL AC-332); the card trail records name a red and a green seat, but nothing checks that the red's evidence commit comes before the green's.
- **Depends on:** none
- **Story:** As Riley, I want the push check to refuse a Done card whose red evidence is not an ancestor of its green evidence, so that test-first is checked by the tool and not only by the coach afterwards.
- **Consumer value:** A card cannot be closed with its fix and its first failing test in the same commit, or with the test after the fix, without the push saying so.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [O] red before green passes**
     - **Given** a card trail record whose red evidence commit is a strict ancestor of its green evidence commit
     - **When** `scripts/mob_process.py check` runs
     - **Then** it prints no line about the order of that card's red and green.
  2. **Scenario: [B] the same commit is refused**
     - **Given** a trail record whose red and green evidence name the same commit, or a red commit that is not an ancestor of the green
     - **When** the check runs
     - **Then** it prints exactly "Card NNN red evidence <sha> is not an earlier commit than its green evidence <sha>" and exits 1.
  3. **Scenario: [E] legacy and Decider evidence are left alone**
     - **Given** a legacy card and a trail whose red or green evidence is a Decider id
     - **When** the check runs
     - **Then** no order line is printed for them.
- **Not in this card:** what counts as a red; the other trail rules.
