# D309: card 466 is taken up with its task force and slice

Proposer: the facilitator, at the kickoff of card #466, the top-ranked Ready card on the live board (read 2026-11-28T10:29:00Z; .mob/records/466/top5-ready.json). Probe 10:28:37Z: agy, claude, grok and qwen ok; codex, copilot and muse at their limits; cursor unavailable. kickoff_check.py passed on .mob/records/466/declaration.json. The task force (D302) is committed in 0d25e63 before any work commit; its roles are this vote's voters.

Expected outcome (D301), observed at the next retro after the card: its process improvement pick names the adopting Decider with its counted tally, and the checker refuses a pick that does not.

## The proposal

Adopt card 466 with the task force and slice below: work in a card-466 branch from main, test-first (red, green, refactor, a coach audit each), the QA revert table on the green before the refactor (D308), every step record ending with a Next line (D308), the product manager's sign-off, the gate with the CLI build first and a fast-forward merge (D296), then the retro with every role's own voice (D302). No push.

## Task force (.mob/records/466/task-force.md)
## Roles picked from the menu (each a working seat in its own fresh context)

D308 keeps card 463's five roles for the next similar checker card; this card is one (a small Python checker reusing card 463's retro reader).

| Role | Assignee kind | Why |
|---|---|---|
| architect | a read-only seat on a committed bundle (agy, D292) | settles how the checker finds the pick section, which D number in it is the adopting Decider, what counts as a tally, and how much of card 463's reader is reused |
| test author (red) | a writing seat (claude sonnet) | writes the three criteria's tests first, with Given/When/Then comments, and declares any characterisation test up front |
| developer (green, refactor) | a writing seat (claude sonnet), a fresh context per step | writes scripts/check-retro-pick.py and the checklist line, and the two retro pick corrections, then one behaviour-preserving refactor |
| QA reviewer | a non-author reviewer in a fresh context (claude opus) | runs the revert table on the green before the refactor (D308) and reviews red, green and refactor against the criteria |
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

Should a member with different domain knowledge or context join? No: the rule checked is the mob's own retro format and decision index (docs/retros/, docs/decisions/INDEX.md), which the architect, the QA reviewer and the product manager read from the committed retros; nothing outside the repository is involved.

## Joined (roles added later; each line before that role's first seat)

(none yet)

## Slice (.mob/records/466/slice.md)

Criteria: the card's three (board/466-*.md): (1) a pick with a Decider and an "<n> of <m>" tally passes; no D number, no tally or no section each exit 1 naming the missing part; (2) a reasoned none passes, a bare none and an unknown Decider (not in docs/decisions/INDEX.md) exit 1; (3) with no argument only retros dated 2026-11-27 or later are checked and the real folder exits 0; checklists/done-retro.md's Decider-pick item names the checker as Evidence:.

Cap: criterion 1, at most 2 cycles
Cap: criterion 2, at most 2 cycles
Cap: criterion 3, at most 2 cycles

Scope window: scripts/check-retro-pick.py (new), tests/test_retro_pick_466.py (new), checklists/done-retro.md (the pick item), and a one-line correction in the "Process improvement pick" sections of docs/retros/card-462-2026-11-28.md and card-463-2026-11-28.md, which today name their adopting Decider (D304, D308) without the counted tally (6 of 6, 5 of 5) that their Decider tally sections record; the correction copies the count from decider-result.json. Reuse of scripts/check-retro-followups.py's reader only by import or a shared helper the architect names; no behaviour change to it.

Existing tests and callers of what changes (D304; searched at 2026-11-28T10:29:59Z with grep over scripts/, tests/, checklists/ and the mob-defaults folder):
- scripts/check-retro-followups.py is used by tests/test_retro_followups_463.py and named in checklists/done-retro.md; if any of it is moved into a shared helper, the red runs tests.test_retro_followups_463 before and after.
- checklists/done-retro.md is read by mob-defaults' loop_checklists.py (outside the repository, not changed); the red runs it before and after (baseline: 5 older decider.md findings).
- docs/retros/ is read by scripts/mob_process.py (tests/test_mob_process.py) and the rename tests; the red runs tests.test_mob_process before and after.
- docs/decisions/INDEX.md is generated by scripts/decision_files.py; the checker only reads it.

Characterisation tests: none are planned. Any test that passes before the green is declared here before the red is committed (TWA line 88). D308: the QA revert table runs on the green before the refactor, and every step record ends with a "Next:" line.

Merge and gate (D296): main merged into card-466, the gate on its tip under the heavy lock (the CLI built first, then dotnet test Avowry.sln --filter "Status!=Pending", plus this card's tests and the full Python suite), then a fast-forward. No push.

## The card


- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`checklists/done-retro.md`, `scripts/check-retro-pick.py`, its tests under `tests/`)
- **Source:** owner ruling of 2026-11-27 08:48 PT part (b) and Decider D291 step 2, check 6. Card 201's retro already writes "Adopted as Decider D296 (3 of 3 counted Yes)"; nothing checks that a pick is carried to a D### this way.
- **Depends on:** 463 (the retro section reader and the 2026-11-27 cutoff are reused from `scripts/check-retro-followups.py`)
- **Story:** As Morgan, I want each retro's "Process improvement pick" to name the Decider that adopted it and its counted tally, so that a process change is a numbered, reviewable decision and not a sentence in a retro.
- **Consumer value:** A pick that was never put to a Decider is found at the retro, before it is applied as if it were adopted.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] a pick with a Decider and a tally**
     - **Given** a retro dated 2026-11-27 or later whose "Process improvement pick" section says "Decider D296 (3 of 3 counted Yes)"
     - **When** `python scripts/check-retro-pick.py <retro>` runs
     - **Then** it exits 0; the same section with no `D<digits>`, with a `D<digits>` and no "<n> of <m>" tally, or with no section at all exits 1 naming the missing part.
  2. **Scenario: [B][E] none, and a Decider that does not exist**
     - **Given** a pick written as `none: <a reason of at least 3 words>`, a bare `none`, and a pick naming D999 where `docs/decisions/` has no D999
     - **When** the script runs on each
     - **Then** the reasoned none exits 0, the bare none exits 1, and the unknown Decider exits 1 naming D999 (the number is looked up in `docs/decisions/INDEX.md`).
  3. **Scenario: [M][I] older retros and the checklist line**
     - **Given** the `docs/retros/` folder and `checklists/done-retro.md`
     - **When** the script runs with no argument and a guard test reads the checklist
     - **Then** only retros dated 2026-11-27 or later are checked and the real folder exits 0; the checklist's "One Decider pick" item names `scripts/check-retro-pick.py` as `Evidence:` and the test fails without it.
- **Not in this card:** changing mob-defaults (`~/mob-crosscli`, including `kickoff_check.py` and `loop_checklists.py`; Dispatch has not cleared it for change); judging whether the tally is arithmetically right beyond "<n> of <m>" with n at most m; running a Decider.
- **Done when:**

    python -m unittest tests.test_retro_pick_466
    python scripts/check-retro-pick.py

## Vote

Yes adopts the card, the task force and the slice. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
