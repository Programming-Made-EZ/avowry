# D306: card 463 is taken up with its task force and slice

Proposer: the facilitator, at the kickoff of card #463, the top-ranked Ready card on the live board (read 2026-11-28T07:08:20Z; .mob/records/463/top5-ready.json). Probe 07:07:08Z: agy, claude, grok and qwen ok; codex, copilot and muse at their limits; cursor unavailable. kickoff_check.py passed on .mob/records/463/declaration.json. The task force (D302) is committed in e5425e8 before any work commit; its roles are this vote's voters.

Expected outcome (D301), observed at the next retro after the card: every follow-up line of that retro is a #id or a reasoned none, and the checker refuses a retro that is not.

## The proposal

Adopt card 463 with the task force and slice below: work in a card-463 branch from main, test-first (red, green, refactor, a coach audit each), a non-author QA review with a revert table, the product manager's sign-off, the gate with the CLI build first and a fast-forward merge (D296), then the retro with every role's own voice (D302). No push.

## Task force (.mob/records/463/task-force.md)
## Roles picked from the menu (each a working seat in its own fresh context)

D304 keeps card 462's task force for the next similar board-tooling card; this card is similar (a small Python checker with tests), so the same roles are picked, less the GitHub API specialist (see below).

| Role | Assignee kind | Why |
|---|---|---|
| architect | a read-only seat on a committed bundle (agy, D292) | settles how the checker finds the section, the follow-up lines and a retro's date, and what counts as a reasoned none |
| test author (red) | a writing seat (claude sonnet) | writes the three criteria's tests first, with Given/When/Then comments, and declares any characterisation test up front |
| developer (green, refactor) | a writing seat (claude sonnet), a fresh context per step | writes scripts/check-retro-followups.py and the checklist line, then one behaviour-preserving refactor |
| QA reviewer | a non-author reviewer in a fresh context (claude opus) | reviews red, green and refactor against the criteria, with a revert table (D304's QA voice) |
| product manager (acceptance sign-off) | a read-only seat on a committed bundle (agy) | signs off each criterion against its test before the gate |

Kickoff Decider voters are these roles (D302): architect, test author, developer and product manager filled by agy, and the QA reviewer's vote by qwen (heavy run, D289).

## Menu roles left out

- GitHub API specialist: the checker reads local files only and makes no GitHub call.
- UX: no user interface; the output is the checker's lines, which the criteria define.
- Security: no credential, network or permission.
- Agile coach: the independent coach audits every cycle; no card seat adds to it.
- Enablement / technical writer: the only text is the checklist line, which criterion 3 defines.
- DevOps: no CI or hook change (not in this card).
- Domain expert in the product language: the card does not touch the compiler or language.

## Domain-knowledge question

Should a member with different domain knowledge or context join? No: the rule checked is the mob's own retro format (D294; docs/retros/card-201-2026-11-27.md and card-462-2026-11-28.md), which the architect, the QA reviewer and the product manager read from the committed retros; nothing outside the repository is involved.

## Joined (roles added later; each line before that role's first seat)

(none yet)

## Slice (.mob/records/463/slice.md)

Criteria: the card's three (board/463-*.md): (1) each follow-up line is a #id or a reasoned none; an empty section, a bare none and a line with neither are each refused naming the line; (2) with no argument, only retros dated 2026-11-27 or later are checked, and the real folder passes; (3) checklists/done-retro.md carries the line, with the checker as Evidence:.

Cap: criterion 1, at most 2 cycles
Cap: criterion 2, at most 2 cycles
Cap: criterion 3, at most 2 cycles

Scope window: scripts/check-retro-followups.py (new), tests/test_retro_followups_463.py (new), checklists/done-retro.md (one line). Not mob-defaults, not scripts/mob_process.py, no hook.

Existing tests and callers of what changes (D304; searched at 2026-11-28T07:09:48Z with grep over scripts/, tests/ and the mob-defaults folder):
- checklists/done-retro.md is read by mob-defaults' loop_checklists.py (outside the repository, not changed; Dispatch has not cleared mob-defaults). The new line keeps the file's existing line format so that reader still parses it; the test author runs loop_checklists.py on the repository before the red and after the green and records both.
- docs/retros/ is read by scripts/mob_process.py (retro_cards and the record checks; tests/test_mob_process.py) and by tests/test_rename_196.py and test_rename_197.py; this card changes no retro and none of them, but the red runs tests/test_mob_process.py before and after.
- Retros dated 2026-11-27 or later today: docs/retros/card-201-2026-11-27.md and card-462-2026-11-28.md; criterion 2 says both pass.

Characterisation tests: none are planned. Any test that passes before the green is declared here before the red is committed (TWA line 88).

Merge and gate (D296): main merged into card-463, the gate on its tip under the heavy lock (the CLI built first, then dotnet test Avowry.sln --filter "Status!=Pending", plus this card's tests and the full Python suite), then a fast-forward. No push.

## The card


- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`checklists/done-retro.md`, `scripts/check-retro-followups.py`, its tests under `tests/`)
- **Source:** owner ruling of 2026-11-27 08:48 PT part (b) ("build the retro/re-rank/top-card checks test-first") and Decider D291 step 2, check 1: four retros (165, 169, 171, 172) left follow-ups that no card carried until card 201's retro filed them by hand.
- **Depends on:** none
- **Story:** As Morgan, I want every retro written from now on to list each follow-up as a card `#id` or `none: <reason>`, checked by a script, so that a follow-up I reviewed is never left in prose that nobody files.
- **Consumer value:** A retro that names a follow-up without a card cannot be marked complete, so the next re-rank starts from a board that holds every follow-up the mob found.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O][E] each follow-up line is a #id or a reasoned none**
     - **Given** a retro under `docs/retros/` dated 2026-11-27 or later with a "Named limits and follow-ups" section
     - **When** `python scripts/check-retro-followups.py <retro>` runs
     - **Then** a section with no follow-up lines, a line carrying neither a `#<digits>` nor a `none: <a reason of at least 3 words>`, and a bare `none` each exit 1 naming the line; a section whose every bullet line carries a `#id` or a reasoned `none: ...` exits 0; a retro with no such section exits 1.
  2. **Scenario: [M][B] many retros, older ones left as written**
     - **Given** the `docs/retros/` folder with retros dated before 2026-11-27 (history, kept as written) and one new retro
     - **When** the script runs with no argument
     - **Then** it checks only the retros dated 2026-11-27 or later, exits 1 naming each failing file and line, and exits 0 on the real folder as it stands (card 201's retro already passes).
  3. **Scenario: [I] the checklist names the check**
     - **Given** `checklists/done-retro.md`
     - **When** a guard test reads it
     - **Then** it holds a line that says each retro follow-up is a `#id` or `none: <reason>` and names `scripts/check-retro-followups.py` as `Evidence:` (not `Gate:`, because mob-defaults' `loop_checklists.py` accepts only its own gate scripts), and the test fails when the line or the script name is missing.
- **Not in this card:** changing mob-defaults (`~/mob-crosscli`, including `kickoff_check.py` and `loop_checklists.py`; Dispatch has not cleared it for change); checking retros dated before 2026-11-27; wiring the check into `scripts/mob_process.py check` or the pre-commit hook (the facilitator runs it at the retro, next to `kickoff_check.py`; a wiring card can follow); whether a filed `#id` exists on the board (the board is not read here).
- **Done when:**

    python -m unittest tests.test_retro_followups_463
    python scripts/check-retro-followups.py

## Vote

Yes adopts the card, the task force and the slice. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
