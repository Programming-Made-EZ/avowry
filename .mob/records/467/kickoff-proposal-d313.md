# D313: card 467 is taken up with its task force and slice

Proposer: the facilitator, at the kickoff of card #467, the top-ranked Ready card on the live board (read 2026-11-28T16:59:25Z; .mob/records/467/top5-ready.json). Probe 16:59:06Z: agy, claude, grok and qwen ok; codex, copilot and muse at their limits; cursor unavailable. kickoff_check.py passed on .mob/records/467/declaration.json. The task force (D302) is committed in d8273ae before any work commit; its roles are this vote's voters.

Expected outcome (D301), observed at the next kickoff after the card: the kickoff stops, with the retro named, when no re-rank note was committed in or after the previous retro's commit.

## The proposal

Adopt card 467 with the task force and slice below: work in a card-467 branch from main, test-first (red, green, refactor, a coach wake after every cycles.jsonl line, each seat on its own probe), the D310 and D312 rules (the contract table of every git call's outcomes before the red; the QA revert table on the green with its count line, re-run on the refactor commit; seat rows only from completion notices), the product manager's sign-off, the gate with the CLI build first and loop_checklists, a fast-forward merge (D296), then the retro with every role's own voice (D302). No push.

## Task force (.mob/records/467/task-force.md)

## Roles picked from the menu (each a working seat in its own fresh context)

D312 keeps card 464's five roles for the next similar checker card; this card is one (a small Python checker reading local git history).

| Role | Assignee kind | Why |
|---|---|---|
| architect | a read-only seat on a committed bundle (agy, D292) | settles how the checker finds the newest retro by commit and the notes' commits, the git ancestry test, the uncommitted-note case, the contract table of every git call's outcomes (D312 (a)), and the runbook sentence |
| test author (red) | a writing seat (claude sonnet) | writes the three criteria's tests first, with Given/When/Then comments, and declares any characterisation test up front |
| developer (green, refactor) | a writing seat (claude sonnet), a fresh context per step | writes scripts/check-rerank-note.py and the runbook sentence, then one behaviour-preserving refactor |
| QA reviewer | a non-author reviewer in a fresh context (claude opus) | runs the revert table on the green before the refactor (D308), ends it with the count line and re-runs its caught mutations on the refactor commit (D310) |
| product manager (acceptance sign-off) | a read-only seat on a committed bundle (agy) | signs off each criterion against its test before the gate |

Kickoff Decider voters are these roles (D302): architect, test author, developer and product manager filled by agy, and the QA reviewer's vote by qwen (heavy run, D289).

## Menu roles left out

- GitHub API specialist: the checker reads local git history only and makes no GitHub or network call.
- UX: no user interface; the output is the checker's lines, which the criteria define.
- Security: no credential, network or permission.
- Agile coach: the independent coach audits every cycle; no card seat adds to it.
- Enablement / technical writer: the only text is the runbook sentence, which criterion 3 defines.
- DevOps: no CI or hook change (not in this card).
- Domain expert in the product language: the card does not touch the compiler or language.

## Domain-knowledge question

Should a member with different domain knowledge or context join? No: the knowledge needed is local git history (git log per path, merge-base --is-ancestor, git status for an uncommitted file), which the architect settles in the design and the tests exercise in temporary repositories; nothing outside the machine is involved.

## Joined (roles added later; each line before that role's first seat)

(none yet)

Inbox read for this cycle start: `inbox_open.py` at 2026-11-28T16:59:05Z (from date -u) gave "open entries: 0; unparsed lines: 0".

## Slice (.mob/records/467/slice.md)

Criteria: the card's three (board/467-*.md): (1) in a temporary git repository with a committed retro and no note under .mob/records/rerank/, `python scripts/check-rerank-note.py --repo R` exits 1 naming the retro; after a note is committed in the same commit as the retro or a later one it exits 0; (2) a note committed before the newest retro's commit, and a note present in the working tree but not committed, each exit 1 saying "older than the retro" or "not committed"; clock and file times play no part; (3) the previous retro is the one whose newest commit is latest in history, and docs/mob/STARTUP.md section 5 says to run `python scripts/check-rerank-note.py --repo .` next to kickoff_check.py and stop when it exits 1, guarded by a test.

Cap: criterion 1, at most 2 cycles
Cap: criterion 2, at most 2 cycles
Cap: criterion 3, at most 2 cycles

Scope window: scripts/check-rerank-note.py (new), tests/test_rerank_note_467.py (new), docs/mob/STARTUP.md section 5 (one sentence). No change to mob-defaults (kickoff_check.py is not cleared for change; this check runs beside it).

Existing tests and callers of what changes (D304; searched at 2026-11-28T16:59:48Z with grep over scripts/, tests/, docs/mob/ and the mob-defaults folder):
- docs/mob/STARTUP.md is read by tests that guard the runbook (the red lists them by grep before writing tests) and by no script; the red runs those tests and tests.test_mob_process before and after.
- .mob/records/rerank/ is written by hand and by the retro records; no script reads it today.
- docs/retros/ is read by scripts/mob_process.py (tests/test_mob_process.py) and the three retro checkers (tests.test_retro_followups_463, tests.test_retro_pick_466, tests.test_retro_pushed_464); none changes.

D312 (a): the architect's design includes a contract table: for each git call, every outcome (each exit code and "anything else"), the stream and exact line, and the path form; the test author maps each row to a test before the red; the green record names any branch beyond the table. D310 (a): the facilitator runs the outside checker on any checked text the design gives before the red. D310 (b): the QA revert table runs on the green with its count line and is re-run on the refactor commit. D312 (b): seat outcome rows only from completion notices.

Characterisation tests: none are planned. Any test that passes before the green is declared here before the red is committed (TWA line 88).

Merge and gate (D296): main merged into card-467, the gate on its tip under the heavy lock (the CLI built first, then dotnet test Avowry.sln --filter "Status!=Pending", plus this card's tests, loop_checklists and the full Python suite; retro-pushed's lines compared with the expected list, D312 (c)), then a fast-forward. No push.

Next: the kickoff Decider D313, its proposal on its own line and verdict first, started by the facilitator after the coach's verdict on these records (AC-126).

## The card



- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/check-rerank-note.py`, `docs/mob/STARTUP.md` section 5, its tests under `tests/`)
- **Source:** owner ruling of 2026-11-27 08:48 PT part (b) and Decider D291 step 2, check 3 ("kickoff_check refusing unless a re-rank note is newer than the previous retro"). Card 201's retro wrote its note `.mob/records/rerank/2026-11-27-card-201-retro.md` inside the retro, so "newer" is read as git order, not clock time.
- **Depends on:** none
- **Story:** As Riley, I want the facilitator's kickoff step to run a check that a re-rank note follows the previous retro, so that the mob never starts a card from an order nobody re-ranked after the last retro.
- **Consumer value:** The next card is picked from a board that was re-ranked after the last retro, and the proof is a committed note, not a remembered step.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] no note, then a note**
     - **Given** a temporary git repository with a retro `docs/retros/card-N-DATE.md` committed and no file under `.mob/records/rerank/`
     - **When** `python scripts/check-rerank-note.py --repo R` runs, then a note is committed in the same commit as the retro or a later one and it runs again
     - **Then** the first run exits 1 naming the retro, and the second exits 0.
  2. **Scenario: [B][E] a note older than the retro, a note never committed**
     - **Given** a note committed before the newest retro's commit, and a note that exists in the working tree but is not committed
     - **When** the script runs on each
     - **Then** both exit 1 (each message says which: "older than the retro" or "not committed"); clock times and file modification times play no part in the answer.
  3. **Scenario: [M][I] the previous retro is the newest by commit, and the runbook names the check**
     - **Given** several retros committed in different orders and `docs/mob/STARTUP.md`
     - **When** the script runs and a guard test reads section 5 of the runbook
     - **Then** the previous retro is the one whose newest commit is latest in history, and the runbook's kickoff step says to run `python scripts/check-rerank-note.py --repo .` next to `kickoff_check.py` and stop when it exits 1; the test fails when that sentence is missing.
- **Not in this card:** changing mob-defaults (`~/mob-crosscli`; `kickoff_check.py` is not changed, because Dispatch has not cleared it for change; this check runs beside it); the content of a re-rank note; applying the re-rank itself (`scripts/board/rerank.py`, card 462).
- **Done when:**

    python -m unittest tests.test_rerank_note_467

## Vote

Yes adopts the card, the task force and the slice. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
