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
