# D319: card 536 is taken up with its task force and slice

Proposer: the facilitator, at the kickoff of card #536, the top-ranked Ready card on the live board (read 2026-11-29T02:07:46Z; .mob/records/536/top5-ready.json; placed there by D318). Probe 02:07:16Z: agy, claude, codex, grok and qwen ok; copilot and muse at their limits; cursor unavailable. kickoff_check.py passed on .mob/records/536/declaration.json, and scripts/check-rerank-note.py exits 0. The task force (D302) is committed in ea4a884 before any work commit; its roles are this vote's voters.

Expected outcome (D301), observed in the push log after the card is Done: a push through the pre-push hook takes under a minute, and push on commit keeps origin within one commit of main.

## The proposal

Adopt card 536 with the task force and slice below: work in a card-536 branch from main, test-first (red, green, refactor, a coach wake after every cycles.jsonl line, each seat on its own probe), the D310, D312 and D314 rules, the product manager's sign-off, the gate and a fast-forward merge (D296), a push through the hook (D315), then the retro with every role's own voice (D302).

## Task force (.mob/records/536/task-force.md)

## Roles picked from the menu (each a working seat in its own fresh context)

D314 keeps card 467's five roles for the next similar checker card; this card changes a checker's internals (scripts/mob_process.py), so the same roles are picked.

| Role | Assignee kind | Why |
|---|---|---|
| architect | a read-only seat on a committed bundle (agy, D292) | settles how the records' first commits and dates are read in one git pass with today's rename behaviour kept, the contract table of every git call (D312 (a)), and how output stays identical |
| test author (red) | a writing seat (claude sonnet) | writes the three criteria's tests first, with Given/When/Then comments, and declares any characterisation test up front |
| developer (green, refactor) | a writing seat (claude sonnet), a fresh context per step | changes check_records in scripts/mob_process.py, then one behaviour-preserving refactor |
| QA reviewer | a non-author reviewer in a fresh context (claude opus) | runs the revert table on the green before the refactor (D308), ends it with the count line and re-runs its caught mutations on the refactor commit (D310) |
| product manager (acceptance sign-off) | a read-only seat on a committed bundle (agy) | signs off each criterion against its test before the gate |

Kickoff Decider voters are these roles (D302): architect, test author, developer and product manager filled by agy, and the QA reviewer's vote by qwen (heavy run, D289).

## Menu roles left out

- GitHub API specialist: the change reads local git history only.
- UX: no user interface; the output is the checker's lines, which the criteria define.
- Security: no credential, network or permission.
- Agile coach: the independent coach audits every cycle; no card seat adds to it.
- Enablement / technical writer: no text changes.
- DevOps: the hook and the CI workflows run the same command and are not changed; the gate measures the push.
- Domain expert in the product language: the card does not touch the compiler or language.

## Domain-knowledge question

Should a member with different domain knowledge or context join? No: the knowledge needed is git's log over many paths at once and its rename following, which the architect settles in the design and the tests exercise in temporary repositories and on today's history; nothing outside the machine is involved.

## Joined (roles added later; each line before that role's first seat)

(none yet)

Inbox read for this cycle start: `inbox_open.py` at 2026-11-29T02:07:16Z (from date -u) gave "open entries: 4; unparsed lines: 0" (the 13:20 PT Dispatch entry, open until this card is Done, and three coach findings).

## Slice (.mob/records/536/slice.md)

Criteria: the card's three (board/536-*.md): (1) on the repository's history the new `python scripts/mob_process.py check` gives the same output and exit code as today's, finishes in under 30 s, and reads the records' first commits with a fixed number of git log calls that does not grow with the number of records (counted with GIT_TRACE in a test); (2) a record added and later renamed keeps the first commit and date that `git log --diff-filter=A --follow` gives; (3) a staged-but-uncommitted record and a shallow clone missing a record's first commit are reported as today's check reports them, with the same exit code and no traceback.

Cap: criterion 1, at most 2 cycles
Cap: criterion 2, at most 2 cycles
Cap: criterion 3, at most 2 cycles

Scope window: scripts/mob_process.py (check_records only: how the records' first commits and dates are read), tests/test_mob_process_536.py (new). No change to what the check enforces, to the pre-push hook (.githooks/pre-push), to the CI workflows (.github/workflows/ci.yml and mob-process.yml run the same command) or to mob-defaults.

Existing tests and callers of what changes (D304; searched at 2026-11-29T02:16:54Z with grep over scripts/, tests/, .githooks/, .github/ and the mob-defaults folder):
- scripts/mob_process.py check is run by .githooks/pre-push (D134), by .github/workflows/ci.yml (the mob-process job) and .github/workflows/mob-process.yml, and by tests/Avowry.Acceptance.Tests/MobProcessAccountability.cs; tests/test_mob_process.py, tests/test_mob_process_repeat_evidence.py, tests/test_check_ci_main.py, tests/test_retro_pick_466.py, tests/test_retro_pushed_464.py, tests/test_run_pairs_217.py, tests/test_wiki_trial.py and tests/test_repeat_evidence.py import or run it. The red runs tests.test_mob_process and tests.test_mob_process_repeat_evidence before and after, and the gate runs the acceptance suite (MobProcessAccountability).
- The baseline for criterion 1: the check's output, exit code and duration on today's history, captured before the green by the test author and committed with the red.

D312 (a): the architect's design gives a contract table for every git call the new reading makes (each exit code and "anything else", the stream and the result), and the test author maps each row to a test before the red. D314 (c): a branch called unreachable needs one real attempt recorded. D310 (b): the QA revert table runs on the green with its count line (per id prefix, D314 (b)) and is re-run on the refactor commit.

Characterisation tests: the old-versus-new comparison of criterion 1 is a characterisation by design: it passes on today's code by construction for the output part and fails only on the duration and call-count parts; it is declared here before the red (TWA line 88).

Merge and gate (D296): main merged into card-536, the gate on its tip under the heavy lock (the CLI built first, then dotnet test Avowry.sln --filter "Status!=Pending", plus this card's tests, loop_checklists and the full Python suite; retro-pushed's lines compared with the expected list), then a fast-forward and a push through the hook (D315), whose duration is the card's live measure.

Next: the kickoff Decider D319, its proposal on its own line and verdict first, started by the facilitator after the coach's verdict on these records (AC-126).

## The card



- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/mob_process.py`, its tests under `tests/`)
- **Source:** card #445 (a finding of 2026-11-16, refined into the card template by Decider D318, which this card supersedes) and the push log of 2026-11-28 (.mob/records/push/push-log.jsonl): under the push-on-commit rule (D315) every push runs `scripts/mob_process.py check` in the pre-push hook (D134), and it took 1115 s, 1505 s and 1518 s on three pushes, because `check_records` runs `git log --diff-filter=A --follow` twice for each card record (65 records today), each a walk of the whole history.
- **Depends on:** none
- **Story:** As Riley, I want the pre-push process check to finish in seconds, so that the mob can push every commit right after writing it, as the push rule requires, without a twenty-minute wait or a refused push.
- **Consumer value:** Push on commit becomes practical: each commit reaches origin within a minute of being written, and the hook still blocks a push that breaks the process rules.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [O] one pass, same answer**
     - **Given** the repository's history as it stands and a copy of today's `mob_process.py`
     - **When** the new `python scripts/mob_process.py check` and the old one run on the same checkout
     - **Then** their output and exit code are identical, the new one finishes in under 30 s, and it reads the records' first commits with a fixed number of git log calls that does not grow with the number of records (counted with GIT_TRACE in a test).
  2. **Scenario: [B] a renamed record keeps its first commit**
     - **Given** a temporary repository where one card record was added, committed, and later renamed, and another was never renamed
     - **When** the check reads their first commits and dates
     - **Then** both match what `git log --diff-filter=A --follow` gives for each, so the rename behaviour of today's check is kept.
  3. **Scenario: [E] a record with no commit and a shallow history**
     - **Given** a record that is staged but not committed, and a shallow clone where a record's first commit is missing
     - **When** the check runs
     - **Then** each is reported as today's check reports it (no traceback), and the exit code is the same as today's.
- **Not in this card:** changing what the check enforces; the pre-push hook itself (D134 keeps it blocking every push); mob-defaults.

## Vote

Yes adopts the card, the task force and the slice. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
