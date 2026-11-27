# A new card is given a Rank when it is created, so it never sits on the board outside the Ready order

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/board/new_card.py`, its tests under `tests/board/`)
- **Source:** owner ruling of 2026-11-27 08:48 PT part (b) and Decider D291 step 2, check 5. `new_card.py` says "It never sets Rank (use rerank.py)", so every card filed at card 201's retro waited for a hand-run re-rank (`.mob/records/rerank/2026-11-27-card-201-retro.md`).
- **Depends on:** 462 (`rerank.plan()` must place cards when a ranked item has no Card number, and the board read must carry no card bodies)
- **Story:** As Morgan, I want `new_card.py --apply` to give the new card a Rank, so that a card I filed is in the Ready order the moment it exists and the picker can see it.
- **Consumer value:** A filed card is never "Ready but unranked"; where it sits is stated in the filing output instead of being left to a later hand-run step.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] a rank at creation**
     - **Given** a fake `gh` runner with a board whose ranked items run 1 to N and a valid draft
     - **When** `new_card.py DRAFT --apply` runs with no placement option
     - **Then** the new item gets Rank N+1 (the end of the order) in the same run, through one `item-edit` call for the Rank field, and no other item's Rank changes.
  2. **Scenario: [M][B] placed after an anchor**
     - **Given** the same board and `--after NNN` naming a ranked card in the middle
     - **When** the command runs
     - **Then** the new card takes the place right after that card, using `rerank.plan()`'s ordering, and only the items whose Rank changes are written; an anchor with no Rank or not on the board exits 2 and creates nothing.
  3. **Scenario: [I][E] dry run and an existing card**
     - **Given** the dry run, and a draft whose card already has a marked issue
     - **When** each runs
     - **Then** the dry run prints the Rank it would set and writes nothing; the existing-issue case still skips creation and sets no Rank; the module's docstring no longer says "It never sets Rank".
- **Not in this card:** changing how ranks are numbered (rerank.py's rule stands); re-ranking cards already on the board; mob-defaults (`~/mob-crosscli`; Dispatch has not cleared it for change).
- **Done when:**

    python -m unittest tests.board.test_board_newcard tests.board.test_new_card_rank_465
