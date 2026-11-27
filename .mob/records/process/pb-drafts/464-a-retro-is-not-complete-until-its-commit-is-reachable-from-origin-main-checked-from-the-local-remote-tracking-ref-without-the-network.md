# A retro is not complete until its commit is reachable from origin/main, checked from the local remote-tracking ref without the network

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`checklists/done-retro.md`, `scripts/check-retro-pushed.py`, its tests under `tests/`)
- **Source:** owner ruling of 2026-11-27 08:48 PT part (b) and Decider D291 step 2, check 2 (the pushed-retros gate). mob-defaults already has `mob_process.py pushed-retros` for card record JSON; the retros under `docs/retros/*.md` that `checklists/done-retro.md` cites it for are not covered by it.
- **Depends on:** none
- **Story:** As Morgan, I want a check that a retro file's last commit is already on origin/main, so that a card is not marked Done on a retro that exists only on one machine.
- **Consumer value:** "The retro is pushed" is a command's exit code read from git, not the facilitator's word; it needs no network, so it runs in tests and under the push hold.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] pushed or not**
     - **Given** a temporary repository whose `origin` is a local bare repository (a file path, no network) and a retro committed on main
     - **When** `python scripts/check-retro-pushed.py <retro>` runs before the push and again after `git push origin main`
     - **Then** the first run exits 1 naming the retro and its commit, and the second exits 0; the check reads `refs/remotes/origin/main` and runs no `git fetch`, `git ls-remote` or `gh` call.
  2. **Scenario: [B][E] a later edit and a missing remote**
     - **Given** a retro pushed and then edited and committed again, and a repository with no `origin` remote or no `refs/remotes/origin/main` ref
     - **When** the script runs
     - **Then** the edited retro exits 1 (its newest commit is not on origin/main), and the repository without the ref exits 1 with "cannot tell" in the message; it never exits 0 when it cannot tell.
  3. **Scenario: [M][I] which retros, and the checklist line**
     - **Given** retros dated before 2026-11-27 and the checklist `checklists/done-retro.md`
     - **When** the script runs with no argument and a guard test reads the checklist
     - **Then** it checks only retros dated 2026-11-27 or later; the checklist has a line "a retro is not complete until its commit is on origin/main" that names `scripts/check-retro-pushed.py` as `Evidence:`, and the test fails when the line is missing.
- **Not in this card:** changing mob-defaults (`~/mob-crosscli`, including `mob_process.py pushed-retros`, `kickoff_check.py` and `loop_checklists.py`; Dispatch has not cleared it for change); a network fetch; the push hold itself (while it stands the real retro reports "not pushed", which is the check working); wiring into the pre-commit or pre-push hook.
- **Done when:**

    python -m unittest tests.test_retro_pushed_464
