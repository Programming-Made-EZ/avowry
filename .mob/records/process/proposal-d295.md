# D295: file card 462 (rerank.py's KeyError and heavy board read) and place it after 447

Proposer: the facilitator, at card 201's retro, under the owner rulings of 2026-11-27 08:49 and 10:02 PT (the mob settles board decisions by Decider). While applying D294, scripts/board/rerank.py failed with ERROR: None: a KeyError on ranked items without a Card number (#422 and #430), and its whole-board read with every card body kept hitting GitHub's secondary rate limit. D294's placements were therefore applied by hand with rerank.plan() (.mob/records/rerank/2026-11-27-card-201-retro.md). The retro rule asks every follow-up to be a filed card or "none: reason"; this defect needs a card.

## The proposal
File the draft below as card 462 with scripts/board/new_card.py --apply (if GitHub assigns another number, the card takes GitHub's number), and place it right after card 447 in the Rank order, beside the other two cards that unblock the loop's own tooling (446 and 447), with the same rerank.plan() method recorded for D294.

## The draft
# rerank.py places cards even when a ranked item has no Card number, and reads the board without card bodies

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/board/rerank.py`, its tests under `tests/`)
- **Source:** card 201's retro, re-rank record `.mob/records/rerank/2026-11-27-card-201-retro.md`: `rerank.py` failed with `ERROR: None` (a KeyError on a ranked item without a Card number; #422 and #430 had none), and its whole-board read with every card body kept hitting GitHub's secondary rate limit, so D294's placements were applied by hand with `rerank.plan()`.
- **Depends on:** none
- **Story:** As Morgan, I want `scripts/board/rerank.py` to place cards on the real board in one run, so that a passed re-rank Decider is applied by the tool it names, not by hand.
- **Consumer value:** A re-rank after a retro is one command whose output is the record, even when the board has an item with a missing field or the account is near GitHub's rate limits.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][E] a ranked item without a Card number**
     - **Given** a board fixture where one ranked item has no Card number field
     - **When** `rerank.plan()` places cards after an anchor
     - **Then** it either places the cards and keeps that item's relative order, or stops with an error that names the item's issue number; it never fails with `KeyError: None` or prints `ERROR: None`.
  2. **Scenario: [O] the board read carries no card bodies**
     - **Given** the command `rerank.py --after NNN --cards ...`
     - **When** a test records the GitHub calls it makes (a fake runner)
     - **Then** the board read asks only for item id, issue number, Status, Rank and Card number, never the card bodies, and a test fails if the read asks for bodies.
  3. **Scenario: [I] a rate limit is reported, not hidden**
     - **Given** a fake runner whose call fails with GitHub's "API rate limit exceeded" message
     - **When** `rerank.py` runs
     - **Then** it exits non-zero with a message naming the rate limit and writes no Rank, and a dry run and an applied run print the same planned changes.
- **Not in this card:** changing how ranks are numbered; new_card.py and generate_archive.py reads (their own cards if needed).

## Vote
Yes files and places the card as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
