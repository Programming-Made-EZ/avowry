# D314: card 467's retro: the task force stays, one follow-up card is filed and placed, and a three-part process pick

Proposer: the facilitator, synthesising the five retro voices of card 467 (.mob/records/467/retro-voices/), each in its own fresh context on its own probe after a coach verdict, each on the service that held the role (D302). The test author's, developer's and QA reviewer's voices come from fresh claude contexts using a neutral committed template with the FILE WRITING paragraph. Every role voted keep.

This card's coach findings: FAIL AC-175 (a facilitator note claimed seat rows that were never written; repaired, with a read-back rule), FAIL AC-198 (the runbook guard changed after QA and the sign-off without a non-author check or a notice to the product manager; escalated to the owner after two audits, then repaired with a QA re-check and a PM notice), and WARNs AC-174 (the cut-off first D313 run), AC-184 (the coach's own miscount of QA's table, which the facilitator repeated; QA's totals were right), AC-189 (a writing seat's quoted heredoc edit, undone; the FILE WRITING paragraph is now required), AC-196 (a seat prompt not committed), AC-197 (the guard change) and AC-199 and AC-207 (Next lines).

## The proposal

1. Members: all five roles stay on the task force for the next similar checker card.
2. Follow-up, filed with scripts/board/new_card.py --apply and placed by scripts/board/rerank.py right after card 527: draft 530 (.mob/records/467/card-drafts/), the re-rank note check asks git once per folder and its quiet edges are pinned (the architect's, developer's and QA reviewer's voices name the 40 s runtime; the test author's, developer's, QA reviewer's and product manager's name Q05, Q33, Q41 and Q46). No card: wiring the check into kickoff_check.py (none: mob-defaults needs a Dispatch OK first); a fake git for the three other-exit rows (none: three voices find no portable way); Q02, Q03, Q13, Q14, Q26, Q27, Q28, Q42 and Q23 (none: unreachable with real git, arbitrary by design, or equivalent); the 15 older Python failures (carried by #447).
3. Process pick, three parts, written into step 7 of docs/process-wiki/rules/cycle-start.md and section 7 of docs/mob/STARTUP.md:
   (a) Bounded guards (all five voices): a test that pins lines of a shared file pins only the card's section and finds lines relative to that section's heading, never by absolute index or the whole file; QA's first revert table on such a guard includes edge rows (a line added, deleted and edited just above and just below the section), each of which must pass all.
   (b) Revert-table totals per id prefix (the QA reviewer's voice): QA's totals line counts every table row and gives the count per id prefix (for example Q, R, B), and whoever corrects a count counts every prefix.
   (c) A real attempt before "unreachable" (the developer's voice): before a record calls a branch untested by choice or unreachable, it records one real attempt to provoke it, next to the claim.
   Expected outcome (D301): on the next similar card, no guard is narrowed or found broken by a merge after the sign-off, no count is corrected twice, and no row a record called unreachable is found reachable by QA; observed in that card's records and the coach's verdicts.

## Draft 530

# The re-rank note check asks git once per folder, and its quiet edges are pinned: a subfolder --repo, a relative --repo and non-Markdown entries

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/check-rerank-note.py`, `tests/test_rerank_note_467.py` or a new test file)
- **Source:** card 467's retro voices (D314) and its QA review (MINOR Q05, Q33, Q41, Q46): the check makes one git call per retro and per note, so it takes about 40 s on the real repository at every kickoff (the architect's, developer's and QA reviewer's voices); and no test pins `--repo <subfolder>` (Q05), a relative `--repo` named as given in the not-a-git line (Q33), or that non-Markdown files and subdirectories under docs/retros/ and .mob/records/rerank/ are ignored (Q41, Q46).
- **Depends on:** 467
- **Story:** As Riley, I want the kickoff's re-rank note check to answer in a few seconds and to keep its answer when it is run from a subfolder or finds stray files, so that running it at every kickoff costs nothing and cannot mislead.
- **Consumer value:** The kickoff check is quick enough to run every time, and its result does not depend on where it is run from or on unrelated files in the folders it reads.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [O] one git call per folder**
     - **Given** a temporary repository with ten retros and ten notes committed in a known order
     - **When** the check runs with git calls counted (for example through GIT_TRACE)
     - **Then** it gives the same line and exit code as today and makes at most a fixed number of git log calls that does not grow with the number of files.
  2. **Scenario: [B] a subfolder and a relative --repo**
     - **Given** a passing repository, and a folder that is not a git repository
     - **When** the check runs with `--repo <a subfolder of the repository>` and with a relative `--repo` for the folder that is not one
     - **Then** the first gives the same pass line as from the root, and the second names the folder exactly as given in its not-a-git line.
  3. **Scenario: [E] stray entries are ignored**
     - **Given** a non-Markdown file and a subdirectory under docs/retros/ and under .mob/records/rerank/
     - **When** the check runs
     - **Then** neither is read as a retro or a note, and the answer is the same as without them.
- **Not in this card:** wiring the check into kickoff_check.py (mob-defaults needs a Dispatch OK); a fake git for the three other-exit rows no real git reaches.

## Vote

Yes adopts the three parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
