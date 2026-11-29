# D318: card #445 (the slow pre-push check) refined into the card template and taken before #465

Proposer: the facilitator. A process call for the mob, not the owner's (Dispatch, 15:52 PT: "put the #445-before-#465 re-rank to the Decider yourself").

Why: under the push-on-commit rule (D315) every commit runs the pre-push hook, whose check took 1115 s, 1505 s, 1518 s and 1629 s on today's pushes (.mob/records/push/push-log.jsonl); one push was refused after 25 minutes; commits wait a push behind. Card #445 holds the cause (two whole-history `git log --follow` walks per card record) and a fix direction, but it is not in the card template and not on the Phrase Board.

Expected outcome (D301): after the card is Done, a push through the hook takes under a minute and push on commit keeps origin within one commit of main; observed in the push log.

## The proposal

1. File the draft below with scripts/board/new_card.py --apply (it supersedes #445 and states its source), then close #445 as not planned with a comment naming the new card and D318.
2. Place the new card first among the Ready cards, directly before #465, with scripts/board/rerank.py --after 467 --cards <new card> (467 is the last card ranked before #465).
3. Its kickoff follows the usual loop (task force, D313-style kickoff Decider, test-first, QA revert table, gate), so the next card the mob works is this one.

## The draft

# The pre-push process check reads every card record's first commit in one git pass and runs in under 30 seconds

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

Yes adopts the three parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
