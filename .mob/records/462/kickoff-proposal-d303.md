# D303: card 462 is taken up with its task force and slice

Proposer: the facilitator, at the kickoff of card #462, the top-ranked Ready card on the live board (read 2026-11-28T01:34:20Z; .mob/records/462/top5-ready.json). Probe 01:33:17Z: agy, claude, grok and qwen ok; codex, copilot and muse at their limits; cursor unavailable. kickoff_check.py passed on .mob/records/462/declaration.json. The task force (D302) is committed in f5fd99a before any work commit; its roles are this vote's voters.

Expected outcome (D301), observed at the card's retro: a re-rank adopted by a Decider is applied by rerank.py in one run, with no hand placement; observed when the next re-rank runs (no KeyError, no body-heavy read, a rate limit named instead of hidden).

## The proposal
Adopt card 462 with the task force and slice below: work in a card-462 branch from main, test-first (red, green, refactor, a coach audit each), a non-author QA review, the product manager's sign-off, the gate with the CLI build first and a fast-forward merge (D296), then the retro with every role's own voice (D302). No push.

## Task force (.mob/records/462/task-force.md)
## Roles picked from the menu (each a working seat in its own fresh context)

| Role | Assignee kind | Why |
|---|---|---|
| architect | a read-only seat on a committed bundle (agy, D292) | settles the shape before red: what plan() does with a ranked item that has no Card number (place, or refuse naming the issue), and the light board query's fields |
| test author (red) | a writing seat (claude sonnet) | writes the three criteria's tests first, with a fake gh runner, so each fails today for the right reason |
| developer (green, refactor) | a writing seat (claude sonnet), a fresh context per step | makes the tests pass in scripts/board/rerank.py only, then one behaviour-preserving refactor |
| GitHub API specialist (card-specific; the domain-knowledge answer) | a read-only seat on a committed bundle (agy) | checks the GraphQL query asks for no bodies and stays light, and that the rate-limit handling tells a secondary limit from the hourly quota |
| QA reviewer | a non-author writing-capable reviewer in a fresh context (claude opus) | reviews red, green and refactor against the three criteria by reading and running the tests |
| product manager (acceptance sign-off) | a read-only seat on a committed bundle (agy) | signs off each criterion against its test before the gate |

Kickoff Decider voters are these roles (D302): architect, test author, developer, GitHub API specialist and product manager filled by agy, and the QA reviewer's vote by qwen (heavy run, D289; one qwen role per vote).

## Menu roles left out

- UX: no user interface; the output is command-line text already defined by the criteria.
- Security: no new credential, token or permission; rerank.py keeps using the existing gh login and writes only the Rank field.
- Agile coach: the independent coach (avowry-coach) audits every cycle; no card seat adds to it.
- Enablement / technical writer: the only user text is rerank.py's help and messages, which the criteria name; no docs page changes.
- DevOps: no CI or workflow change (not in this card).
- Domain expert in the product language: the card does not touch the compiler or language.

## Domain-knowledge question

Should a member with different domain knowledge or context join? Yes: the GitHub API specialist above, because the card's failures came from the GraphQL Projects API (a missing field) and its secondary rate limit, which the writing seats know only generally.

## Joined (roles added later; each line before that role's first seat)

(none yet)

## Slice (.mob/records/462/slice.md)

Criteria (the card's three; see board/462-*.md):
1. A ranked item without a Card number: rerank.plan() places the cards and keeps that item's relative order, or stops with an error naming its issue number; never KeyError: None or ERROR: None.
2. The board read asks only for item id, issue number, Status, Rank and Card number, never the card bodies; a test fails if it asks for bodies.
3. A rate-limit failure exits non-zero naming the rate limit and writes no Rank; a dry run and an applied run print the same planned changes.

Cap: criterion 1, at most 2 cycles
Cap: criterion 2, at most 2 cycles
Cap: criterion 3, at most 2 cycles

Scope window: scripts/board/rerank.py and its tests under tests/ (new file tests/test_rerank_462.py). Not new_card.py, generate_archive.py or set_fields.py beyond what rerank.py imports. No real GitHub call in any test.

Merge and gate (D296): main is merged into card-462, the gate (dotnet build src/Avowry.Cli, then dotnet test Avowry.sln --filter "Status!=Pending", plus the board tests) runs on card-462's tip under the heavy lock, and main is fast-forwarded. No push (the hold stands).

## The card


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
Yes adopts the card, the task force and the slice. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
