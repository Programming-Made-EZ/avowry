# The board's process cards that the D317 audit dropped or folded are closed, each after its body is read, with a comment naming D317 and its audit row

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (the Mob Board and Phrase Board cards listed in .mob/records/process/owner-2026-11-28/audit-d317.md, sources 4a to 4c; `scripts/board/`)
- **Source:** Decider D317 part 4: the audit of 2026-11-28 found about 60 open process cards on the Mob Board (40 of them twins of docs/retros/experiments.md entries, kept open after the 2026-11-07 ruling that process improvements are not issues) whose call is drop or fold; the calls were made from titles only, so each card's body is read before it is closed.
- **Depends on:** none
- **Story:** As Riley, I want every process card the audit dropped or folded to be closed with a comment that says where its item went, so that the boards hold only real work and no process item survives outside a retro hypothesis.
- **Consumer value:** The boards show only product work and real tooling defects, and each closed card points to the audit row that decided it.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] each card read, then closed with its row**
     - **Given** each card the audit's sources 4a to 4c call drop-candidate or rewrite-and-fold
     - **When** its body is read and confirms the call
     - **Then** it is closed as not planned with a comment naming D317 and its audit row id, and a committed record lists every card with its row, the call, the body's confirmation and the close time.
  2. **Scenario: [B] a body that disagrees with the title**
     - **Given** a card whose body shows a live product need or a tooling defect not covered elsewhere
     - **When** it is read
     - **Then** it is not closed; the record says why, and a tooling defect stays open as a bug card.
  3. **Scenario: [M] nothing left behind**
     - **Given** the audit's list and the boards after the run
     - **When** a check compares them
     - **Then** every listed card is either closed with its comment or named in the record as kept, with its reason.
- **Not in this card:** product cards; changing any card that the audit called fits; deleting anything.
