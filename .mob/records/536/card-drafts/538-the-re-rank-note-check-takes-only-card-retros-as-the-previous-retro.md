# The re-rank note check takes only card retros as the previous retro, not any Markdown file under docs/retros/

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/check-rerank-note.py`, `tests/test_rerank_note_467.py` or a new test file)
- **Source:** card 536's kickoff (2026-11-29 02:07Z, .mob/records/rerank/2026-11-29-d317-d318.md): `scripts/check-rerank-note.py --repo .` exited 1 with "older than the retro (docs/retros/experiments.md)", because it treats every `*.md` file under docs/retros/ as a retro, and docs/retros/experiments.md (no longer a retro list since D317) had the newest commit. The other retro checkers read only card retros named `card-NNN-YYYY-MM-DD.md` with a `Cards:` line.
- **Depends on:** 467
- **Story:** As Riley, I want the kickoff's re-rank check to measure the time since the last real retro, so that an edit to another file under docs/retros/ never stops a kickoff or hides a missing note.
- **Consumer value:** The kickoff stops only when a real retro has no re-rank note after it.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] only card retros count**
     - **Given** a temporary repository with a card retro `docs/retros/card-1-2026-11-27.md`, a re-rank note committed after it, and a later commit to `docs/retros/experiments.md`
     - **When** the check runs
     - **Then** it exits 0 naming the card retro, and the later commit to experiments.md plays no part.
  2. **Scenario: [B] a card retro by name and by its Cards line**
     - **Given** a file named like a card retro but without a `Cards:` line, and one with the line
     - **When** the check runs
     - **Then** it follows the same rule as scripts/check-retro-followups.py for what a retro is (reused by import), and the two checkers agree on every file.
  3. **Scenario: [E] no card retro at all**
     - **Given** docs/retros/ holding only non-card files
     - **When** the check runs
     - **Then** it prints `docs/retros: no retro found` and exits 1, as for an empty folder.
- **Not in this card:** the runtime of the check (card #530); mob-defaults.
