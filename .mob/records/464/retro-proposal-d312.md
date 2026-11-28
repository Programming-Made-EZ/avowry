# D312: card 464's retro: the task force stays, one follow-up card is filed and placed, and a three-part process pick

Proposer: the facilitator, synthesising the five retro voices of card 464 (.mob/records/464/retro-voices/), each in its own fresh context on its own probe after a coach verdict (D302). The architect's and product manager's voices are agy seats that held those roles; the test author's, developer's and QA reviewer's voices are fresh claude contexts speaking from the committed records for the claude seats that held those roles, from a neutral committed template that hides the other voices. Every role voted keep.

This card's coach findings: FAIL AC-139 (a near miss on the push hold: an unquoted heredoc ran `git push origin main`, which the pre-push hook refused; repaired with a rule), and WARNs AC-134 (seat rows uncommitted at a line), AC-150 (a refactor record time), AC-151 (a resumed seat with no seat row) and AC-152 (a resumed seat on an old probe; now a rule). The QA seat's first outcome row was logged from an interim notice (571.5 s, corrected to the harness's 945.6 s, which exceeds the 923 s between its launch row and its outcome row because that outcome row's timestamp is the moment of the interim notice, while the seat was still running; the correction changed only the duration, not the row's timestamp).

## The proposal

1. Members: all five roles stay on the task force for the next similar checker card.
2. Follow-up, filed with scripts/board/new_card.py --apply and placed by scripts/board/rerank.py right after card 524: draft 527 (.mob/records/464/card-drafts/), the push check names each retro relative to the repository root (all five voices name the absolute-path output; QA's M39). No card: M05, M23 and M25 (none: three voices show no behaviour can differ); wiring the check into a hook (none: a pre-push hook would refuse the very push that carries the retro); mob-defaults' pushed-retros (none: mob-defaults needs a Dispatch OK); the gate's 15 older failures (carried by #447).
3. Process pick, three parts, written into step 7 of docs/process-wiki/rules/cycle-start.md and section 7 of docs/mob/STARTUP.md:
   (a) A contract table before the red (the architect's, product manager's and QA reviewer's picks; the test author's and developer's point the same way): the design gives, for every subprocess or external call, each outcome (each exit code and "anything else"), the stream and exact line for each, and the path form; the test author maps each row to a test before the red is committed; the green record names any branch beyond the table as tested or "untested, by choice".
   (b) A seat's outcome row is written only from the harness's completion notice for that run (the QA reviewer's follow-up, from the 571.5 s row).
   (c) While the push hold stands, the gate compares check-retro-pushed.py's lines with the expected list of unpushed retros instead of accepting its exit 1 by reading (the QA reviewer's follow-up).
   Expected outcome (D301): on the next similar card, QA's first "covered by new tests" list holds nothing the design's table did not name, no facilitator note is needed to settle an output form between design and red, and no seat row is corrected after the fact; observed in that card's slice, review.md and seat-use rows.

## Draft 527

# The retro push check names each retro relative to the repository root, never by an absolute path holding the home folder

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/check-retro-pushed.py`, `tests/test_retro_pushed_464.py` or a new test file)
- **Source:** card 464's gate (.mob/records/464/gate.md: in no-argument mode the check printed each retro by its absolute path, which holds the account's home folder, and the gate record had to rewrite it as ~), its QA review (MINOR M39: no test passes a relative path argument) and all five retro voices (D312).
- **Depends on:** 464
- **Story:** As Morgan, I want the retro push check to name each retro by its path relative to the repository root, so that its output can be pasted into a record or a log without exposing the machine's home folder.
- **Consumer value:** The check's lines are safe to commit as evidence, and they read the same on every machine.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] no-argument mode prints repository-relative paths**
     - **Given** a temporary repository with an unpushed retro under docs/retros/ dated 2026-11-27 or later
     - **When** the check runs with no argument and with `--root <repo>`
     - **Then** its line names `docs/retros/<retro>` with forward slashes, and no line holds the temporary folder's absolute path.
  2. **Scenario: [I] a relative argument is named as given**
     - **Given** a pushed retro passed as a relative path from the repository root, and the same retro passed as an absolute path
     - **When** the check runs on each
     - **Then** both lines name `docs/retros/<retro>`, the pushed line on stdout, and both exit 0.
  3. **Scenario: [E] cannot-tell lines follow the same rule**
     - **Given** a retro with no commit yet and a repository with no origin remote
     - **When** the check runs
     - **Then** each cannot-tell line names the retro relative to the root, and a path outside the repository is named as given.
- **Not in this card:** wiring the check into a git hook (a pre-push hook would refuse the very push that carries the retro); changing mob-defaults' `mob_process.py pushed-retros` (Dispatch has not cleared mob-defaults for change); any network call.

## Vote

Yes adopts the three parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
