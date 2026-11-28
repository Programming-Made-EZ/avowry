# D304: card 462's retro: the task force stays, two follow-up cards are filed and placed, and the process pick

Proposer: the facilitator, synthesising the six retro voices of card 462 (.mob/records/462/retro-voices/: architect, test author, developer, GitHub API specialist, QA reviewer, product manager; each written in its own fresh context, D302).

## The proposal
1. Members: every role votes keep, and all six stay on the task force for the next similar board-tooling card (architect, test author, developer, GitHub API specialist, QA reviewer, product manager); none is dropped.
2. Follow-ups: file the two drafts below (.mob/records/462/card-drafts/) with scripts/board/new_card.py --apply as cards 514 (rerank.py's tests pin the page-2 query, the first-page ids and a later-page rate limit; the docstring fixed) and 515 (gh_runner does not retry a rate limit on short waits), and place them with scripts/board/rerank.py itself right after card 468, the end of the loop-check block, so the tool this card fixed applies its own retro's re-rank. The retro's other follow-ups are inside these two cards; the title field stays (accepted at sign-off) and the born-green characterisation tests are recorded as a finding (declared late in slice Amendment 1).
3. Process pick (from the test author's and the developer's voices): before the red of a card that changes an existing module, the slice lists the existing tests and callers of that module (found with a search of tests/ and scripts/) and names who updates each fake; the red runs those suites, and the green brief names them. Expected outcome (D301): no green step breaks older tests by surprise and no seat is resumed off the record; observed at the next such card's green record, which shows those suites passing before and after with no "needs a decision" line.

## Draft 514
# rerank.py's tests pin the page-2 query, the first-page ids and a rate limit on a later page

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`tests/test_rerank_462.py` and `scripts/board/rerank.py`)
- **Source:** card 462's QA review (.mob/records/462/review.md) and its retro voices: a garbage page-2 query, the ids read from the last page, the read's rate-limit wrapper removed and the missing-id refusal removed all passed every test, because the fake gh ignores the query text and fails every call alike; the docstring at rerank.py line 6 still says every page yields the ids.
- **Depends on:** 462
- **Story:** As Morgan, I want rerank.py's tests to fail when its board query or its rate-limit handling is broken on a later page, so that a re-rank tool that passes its tests also works on the real board.
- **Consumer value:** A change to rerank.py's paging or error handling cannot pass the tests while breaking a real re-rank.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] the fake checks the query text**
     - **Given** a fake gh that answers the first page only when the query asks for the project id and the Rank field id, and later pages only when the query carries the cursor and does not ask for the ids
     - **When** rerank.py reads a two-page board
     - **Then** the tests pass on today's rerank.py and fail when the page-2 query is broken, when the first-page query is sent on every page, or when the ids are taken from the last page.
  2. **Scenario: [E] a rate limit on page 2**
     - **Given** a fake gh whose page-2 call fails the way gh does (exit 1, the message on stderr, through set_fields.gh_runner)
     - **When** rerank.py runs, dry and applied
     - **Then** it exits non-zero, the output names the rate limit and says nothing was written, and no item-edit call is made; the test fails if the read's rate-limit wrapper is removed.
  3. **Scenario: [I] the remaining messages are pinned**
     - **Given** a ranked item without a Card number and without an issue number, and a failed item-edit under a rate limit
     - **When** rerank.py runs
     - **Then** the refusal names the item id and the failed-edit message carries the rate-limit note, each pinned by a test; the module docstring says only the first page asks for the ids.
- **Not in this card:** gh_runner's retry waits (card 515); dropping the title field (accepted at card 462's sign-off).

## Draft 515
# The board scripts' gh runner does not retry a rate-limit failure on short waits

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/board/set_fields.py` gh_runner, used by rerank.py, new_card.py and set_fields.py; its tests under `tests/`)
- **Source:** card 462's GitHub API specialist review (.mob/records/462/api-review.md, MINOR 2) and QA review: gh_runner treats "rate limit" as transient and retries after 2, 4 and 6 seconds, so a page that hits GitHub's secondary rate limit is sent four times, which can lengthen the limit; GitHub asks clients to wait a minute or more.
- **Depends on:** none
- **Story:** As Morgan, I want the board scripts to stop at a rate limit instead of retrying it within seconds, so that a run that hits GitHub's limit ends quickly with a clear message and does not make the limit worse.
- **Consumer value:** A re-rank, a card filing or a field update that meets a rate limit fails once, names the limit and leaves the account in no worse state.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][E] a rate limit is not retried on short waits**
     - **Given** a fake subprocess whose gh call fails with a primary or a secondary rate-limit message
     - **When** gh_runner runs the call
     - **Then** the call is made once (or retried only after a wait of at least 60 seconds, injected in the test), and the raised error names the rate limit.
  2. **Scenario: [O] other transient errors keep their retry**
     - **Given** a fake gh call that fails once with "502" and then succeeds
     - **When** gh_runner runs it
     - **Then** it retries as today and returns the output.
  3. **Scenario: [I] every caller still reports the limit**
     - **Given** rerank.py, new_card.py and set_fields.py with a fake gh that fails on a rate limit
     - **When** each runs
     - **Then** each exits non-zero with a message naming the rate limit and writes nothing after the failure.
- **Not in this card:** rerank.py's own tests (card 514); any change to how often the scripts read the board.

## Vote
Yes adopts the three parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
