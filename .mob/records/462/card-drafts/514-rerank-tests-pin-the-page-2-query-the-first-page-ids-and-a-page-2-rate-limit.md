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
