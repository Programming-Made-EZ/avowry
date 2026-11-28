# D311: card 464 is taken up with its task force and slice

Proposer: the facilitator, at the kickoff of card #464, the top-ranked Ready card on the live board (read 2026-11-28T13:39:41Z; .mob/records/464/top5-ready.json). Probe 13:39:23Z: agy, claude, grok and qwen ok; codex, copilot and muse at their limits; cursor unavailable. kickoff_check.py passed on .mob/records/464/declaration.json. The task force (D302) is committed in a6290ba before any work commit; its roles are this vote's voters.

Expected outcome (D301), observed at the next retro after the card: a card is no longer marked Done on a retro whose commit is only local without the check saying so; while the push hold stands the check reports the real retros as not pushed.

## The proposal

Adopt card 464 with the task force and slice below: work in a card-464 branch from main, test-first (red, green, refactor, a coach wake after every cycles.jsonl line, each seat on its own probe), the D310 rules (the outside checker on the architect's checklist line before the red; the QA revert table on the green with its count line, re-run on the refactor commit), the product manager's sign-off, the gate with the CLI build first and loop_checklists, a fast-forward merge (D296), then the retro with every role's own voice (D302). No push.

## Task force (.mob/records/464/task-force.md)
## Roles picked from the menu (each a working seat in its own fresh context)

D310 keeps card 466's five roles for the next similar checker card; this card is one (a small Python checker reusing card 463's retro date rules, reading local git refs).

| Role | Assignee kind | Why |
|---|---|---|
| architect | a read-only seat on a committed bundle (agy, D292) | settles how the checker finds a retro's newest commit and tests it against refs/remotes/origin/main with local git only, what "cannot tell" covers, the exit codes and lines, and the checklist line |
| test author (red) | a writing seat (claude sonnet) | writes the three criteria's tests first, with Given/When/Then comments, and declares any characterisation test up front |
| developer (green, refactor) | a writing seat (claude sonnet), a fresh context per step | writes scripts/check-retro-pushed.py and the checklist line, then one behaviour-preserving refactor |
| QA reviewer | a non-author reviewer in a fresh context (claude opus) | runs the revert table on the green before the refactor (D308), ends it with the count line and re-runs its caught mutations on the refactor commit (D310) |
| product manager (acceptance sign-off) | a read-only seat on a committed bundle (agy) | signs off each criterion against its test before the gate |

Kickoff Decider voters are these roles (D302): architect, test author, developer and product manager filled by agy, and the QA reviewer's vote by qwen (heavy run, D289).

## Menu roles left out

- GitHub API specialist: the checker reads local git refs only and makes no GitHub or network call (criterion 1 forbids one).
- UX: no user interface; the output is the checker's lines, which the criteria define.
- Security: no credential, network or permission.
- Agile coach: the independent coach audits every cycle; no card seat adds to it.
- Enablement / technical writer: the only text is the checklist line, which criterion 3 defines.
- DevOps: no CI or hook change (not in this card).
- Domain expert in the product language: the card does not touch the compiler or language.

## Domain-knowledge question

Should a member with different domain knowledge or context join? No: the knowledge needed is local git (refs/remotes/origin/main, merge-base --is-ancestor, a bare repository as a file-path remote), which the architect settles in the design and the tests exercise in temporary repositories; nothing outside the machine is involved.

## Joined (roles added later; each line before that role's first seat)

(none yet)

Inbox read for this cycle start (coach note at the kickoff audit): `inbox_open.py` at 2026-11-28T13:42:42Z (from date -u) gave "open entries: 0; unparsed lines: 0"; the earlier read right after card 466's Done verdict gave the same result but its time was not recorded.

## Slice (.mob/records/464/slice.md)

Criteria: the card's three (board/464-*.md): (1) in a temporary repository whose origin is a local bare repository, a committed retro exits 1 naming the retro and its commit before `git push origin main` and 0 after; the check reads refs/remotes/origin/main and runs no fetch, ls-remote or gh; (2) a retro pushed and then edited and committed again exits 1, and a repository with no origin remote or no refs/remotes/origin/main exits 1 with "cannot tell", never 0; (3) with no argument only retros dated 2026-11-27 or later are checked; checklists/done-retro.md gains the line "a retro is not complete until its commit is on origin/main" naming scripts/check-retro-pushed.py as Evidence:, guarded by a test.

Cap: criterion 1, at most 2 cycles
Cap: criterion 2, at most 2 cycles
Cap: criterion 3, at most 2 cycles

Scope window: scripts/check-retro-pushed.py (new), tests/test_retro_pushed_464.py (new), checklists/done-retro.md (one new line). The retro date and cutoff rules are reused from scripts/check-retro-followups.py by import, with no behaviour change to it. Under the push hold the real retros report "not pushed", which the card names as the check working, so no test expects the real folder to exit 0.

Existing tests and callers of what changes (D304; searched at 2026-11-28T13:40:27Z with grep over scripts/, tests/, checklists/ and the mob-defaults folder):
- checklists/done-retro.md is read by mob-defaults' loop_checklists.py (outside the repository, not changed) and guarded by tests/test_retro_followups_463.py and tests/test_retro_pick_466.py (each guards its own line); the red runs tests.test_retro_followups_463, tests.test_retro_pick_466 and loop_checklists before and after (baseline: 5 older decider.md problems).
- scripts/check-retro-followups.py is imported by scripts/check-retro-pick.py; if this card imports it too, nothing in it changes.
- docs/retros/ is read by scripts/mob_process.py (tests/test_mob_process.py); the red runs tests.test_mob_process before and after.

D310 (a): the facilitator runs loop_checklists.py on the architect's exact checklist line before the red is seated, and the gate runs loop_checklists.py with no new problem against the baseline. D310 (b): the QA revert table runs on the green before the refactor, ends with the count line, and its caught mutations are re-run on the refactor commit before the sign-off; the test author lists each boundary the design names before the red is committed.

Characterisation tests: none are planned. Any test that passes before the green is declared here before the red is committed (TWA line 88).

Merge and gate (D296): main merged into card-464, the gate on its tip under the heavy lock (the CLI built first, then dotnet test Avowry.sln --filter "Status!=Pending", plus this card's tests, loop_checklists and the full Python suite), then a fast-forward. No push.

## The card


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

## Vote

Yes adopts the card, the task force and the slice. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
