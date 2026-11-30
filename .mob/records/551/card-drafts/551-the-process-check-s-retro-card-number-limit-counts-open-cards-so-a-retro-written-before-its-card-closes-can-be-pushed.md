# The process check's retro card-number limit counts open cards, so a retro written before its card closes can be pushed

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/mob_process.py` run_check, tests under `tests/`)
- **Source:** card 536's retro push was refused on 2026-11-30 (coach WARN AC-328; push-log.jsonl): "docs/retros/card-536-2026-11-29.md Cards number 536 exceeds the audit maximum 517". run_check sets the maximum to the highest closed issue number plus 50, but a retro is committed before its card closes (the agreement's retro rule), and issue numbers jump because issues and Discussions share one counter; so any retro for an open card above that limit blocks every push.
- **Depends on:** none
- **Story:** As Riley, I want the retro check's card-number limit to count the open cards on the board, so that a retro committed before its card closes can be pushed while a mistyped card number is still caught.
- **Consumer value:** The retro and Done steps run in their required order without the push being refused, and a far-off typo in a retro's Cards line is still refused.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [O] an open card's retro passes**
     - **Given** closed issues up to 467, a board file board/536-some-card.md, and a retro whose Cards line is 536
     - **When** `scripts/mob_process.py check` runs
     - **Then** it prints no "exceeds the audit maximum" line for that retro.
  2. **Scenario: [B] the limit is the highest card on the board or closed, plus 50**
     - **Given** the highest closed issue 467 and the highest board file 548
     - **When** retros name cards 598 and 599
     - **Then** 598 passes and 599 is refused with "Cards number 599 exceeds the audit maximum 598".
  3. **Scenario: [E] no board files**
     - **Given** an empty board folder
     - **When** the check runs
     - **Then** the limit is the highest closed issue plus 50, as today, and its output is otherwise unchanged.
- **Not in this card:** what the retro must contain; the Cards line's format.
