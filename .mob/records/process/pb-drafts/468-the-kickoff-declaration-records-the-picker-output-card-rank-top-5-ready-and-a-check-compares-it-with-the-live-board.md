# The kickoff declaration records the picker output (card, rank, top 5 Ready) and a check compares it with the live board

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/check-kickoff-pick.py`, `docs/mob/STARTUP.md` section 5, its tests under `tests/`)
- **Source:** owner ruling of 2026-11-27 08:48 PT part (b) and Decider D291 step 2, check 4 ("the declaration recording the picker output (card, rank, top 5 Ready) with kickoff_check comparing it with the live board"). `.mob/records/201/declaration.json` holds seats and `no_fit` only, so nothing proves the card started was the top Ready card.
- **Depends on:** 462 (the light board read without card bodies)
- **Story:** As Riley, I want the kickoff declaration to carry the picker's card, rank and top five Ready cards, and a check to compare them with the live board, so that the card I start is the card the board ranks first.
- **Consumer value:** A card started out of order, or from a board that changed after the pick, is caught at kickoff by a command, not by the coach after the cycle.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] the picker output is printed in the declaration's form**
     - **Given** a fake `gh` runner with a board of Ready, In Progress and Done cards with Ranks and Depends on
     - **When** `python scripts/check-kickoff-pick.py --print` runs
     - **Then** it prints a JSON `pick` object with the card (the first Ready card by Rank whose dependencies are Done, as `check_real_board.expected_pick` decides), its rank and the five first Ready cards with their ranks, and the read asks only for item id, issue number, Status, Rank, Card number and Depends on, never card bodies.
  2. **Scenario: [B][E] the declaration against the live board**
     - **Given** a declaration whose `pick` matches the board, one whose card differs, one whose top five differs in order or content, and one with no `pick`
     - **When** `python scripts/check-kickoff-pick.py --declaration FILE` runs on each
     - **Then** the matching one exits 0 and each other exits 1 naming the differing slot or the missing `pick`; a declaration for a card other than the board's pick exits 1 unless it carries a `deviation` line that names a reason.
  3. **Scenario: [I] kickoff_check.py is untouched and the runbook names the check**
     - **Given** the mob-defaults `kickoff_check.py` and `docs/mob/STARTUP.md`
     - **When** a guard test reads the runbook and runs `kickoff_check.py` on a declaration with a `pick` key
     - **Then** the runbook's kickoff step says to run this check next to `kickoff_check.py` and stop when it exits 1, and `kickoff_check.py` still accepts the declaration (it ignores the extra key); the test fails when either is not so.
- **Not in this card:** changing mob-defaults (`~/mob-crosscli`; `kickoff_check.py` is not changed, because Dispatch has not cleared it for change; this check runs beside it); declarations already written (card 201's declaration is not re-checked); choosing a different picker rule.
- **Done when:**

    python -m unittest tests.test_kickoff_pick_468
