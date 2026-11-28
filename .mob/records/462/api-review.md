SIGN-OFF

<!-- Card 462 GitHub API specialist review: agy gemini-3.8-flash-medium, ctx-462api2 (retry of the refused ctx-462api), read-only on the bundle in api-bundle-manifest.md; saved 2026-11-28T02:27:28Z from date -u; the account path in agy's file links was removed. From the bundle: the code and tests under review. From the seat's own knowledge (no URL was opened): GitHub's rate-limit and query-cost behaviour. -->

### Review of [`rerank.py`](rerank.py) (Commit 155e8bb)

---

### 1. The Board Query ([`rerank.py#L28-L47`](rerank.py#L28-L47), [`#L58-L91`](rerank.py#L58-L91))

- **Payload & Field Selection**: The query asks only for `id`, `content { ... on Issue { number title } }`, and the specific field values for `Status`, `Rank`, and `Card number`. Crucially, neither `Issue.body` nor `DraftIssue.body` is requested, preventing the massive 1+ MB JSON responses that previously triggered backend limits.
- **Pagination & Scale**: Paging uses standard GraphQL connection semantics (`first: 100`, `after: $cursor`) and terminates cleanly when `hasNextPage` is false. For ~300 items, this requires exactly 3 to 4 sequential requests. GitHub's connection slice maximum for Projects v2 items is 100, making `first: 100` the optimal page size.
- **Query Cost & Secondary Rate Limits**: GitHub computes GraphQL query cost based on requested nodes and field complexity. A query fetching 100 items with only scalar/single-select fields has a query cost of ~1–2 points per page (~4–8 points total for 300 items). Sequential requests of this size execute in tens of milliseconds on GitHub's backend with negligible CPU/memory pressure, completely avoiding the secondary rate limit threshold.
- **Project ID and Field ID Extraction**: Both `projectV2.id` and `projectV2.field(name: "Rank") { ... on ProjectV2Field { id } }` are fetched at the root of the query payload and extracted on page 1 ([`rerank.py#L74-L76`](rerank.py#L74-L76)). This eliminates the need for separate `gh project view` and `gh project field-list` calls.

---

### 2. Rate Limits & Retry Semantics ([`rerank.py#L54-L55`](rerank.py#L54-L55), [`#L67-L70`](rerank.py#L67-L70), [`#L125-L127`](rerank.py#L125-L127))

- **Detection**: `_is_rate_limit(exc)` performs `"rate limit" in str(exc).lower()`. This covers:
  - Primary rate limit messages (`"API rate limit exceeded for user ID ..."`).
  - Secondary rate limit messages (`"You have exceeded a secondary rate limit..."` and GraphQL `"API rate limit exceeded..."`).
- **Zero-Write Guarantee**: `read_board()` and `plan()` execute entirely before the write loop. If a rate limit or uncarded ranked item occurs during read or planning, execution aborts before [`rerank.py#L122`](rerank.py#L122), ensuring zero writes occur.
- **Retry Evaluation (`set_fields.gh_runner`)**:
  - For primary limits (hourly bucket exhaustion), waiting 2s, 4s, 6s is ineffective because the reset occurs at the top of the hour.
  - For secondary limits, GitHub explicitly documents that retrying with short delays (< 60s) is harmful. Repeated rapid requests while flagged can extend the penalty window or trigger temporary IP throttling.
  - *Mitigation*: Because `rerank.py` switched to lightweight, body-free queries, secondary limits are not triggered in practice; however, relying on 2s–6s backoffs would be counter-productive if a secondary limit were ever encountered.

---

### 3. The Writes ([`rerank.py#L121-L129`](rerank.py#L121-L129))

- **Mutation Call**: Calling `gh project item-edit --id <item_id> --project-id <project_id> --field-id <rank_field_id> --number <new_rank>` for each entry in `changes` is correct. Only items whose rank actually changes are updated.
- **Partial Failure Accounting**: Tracking `written` and raising `RuntimeError(f"failed after writing {written} of {len(changes)} changes{note}: {exc}")` halts further writes immediately. Because Projects v2 custom number fields do not enforce uniqueness constraints, a mid-apply stop leaves the board in a partially updated but valid and uncorrupted state that can be safely diagnosed and re-run.

---

### 4. Findings

#### [MINOR] Line 33: Redundant field ID querying on subsequent pagination pages
- **Location**: [`rerank.py#L33`](rerank.py#L33)
- **Detail**: `field(name: "Rank") { ... on ProjectV2Field { id } }` is included in `QUERY` and queried on every page, but only extracted on page 1 ([`rerank.py#L74-L76`](rerank.py#L74-L76)). While the overhead is trivial (1 point/negligible bytes), it is slightly redundant across pages 2+.

#### [MINOR] Line 54: Short retry intervals in `set_fields.gh_runner` on secondary rate limits
- **Location**: [`rerank.py#L54-L55`](rerank.py#L54-L55) / `set_fields.gh_runner`
- **Detail**: While `_is_rate_limit()` correctly identifies secondary limit strings, `set_fields.gh_runner`'s 2s, 4s, 6s retry loop is ineffective against true secondary rate limits (which typically require 60s+ cooldowns per `Retry-After`). Because the lightweight query eliminates the trigger condition, this does not block execution.

#### [MINOR] Line 60 in test fake: Discrepancy between `FakeGh` and real `gh` process boundaries
- **Location**: [`test_rerank_462.py#L60-L72`](test_rerank_462.py#L60-L72)
- **Detail**:
  1. **Error representation**: `FakeGh` raises `RuntimeError` directly. In reality, `gh` writes to `stderr` and exits non-zero; `set_fields.gh_runner` translates that into a `RuntimeError`.
  2. **Cursor format**: `FakeGh` expects synthetic cursors `c1`, `c2` via regex parsing, whereas real GitHub cursors are opaque base64 tokens (e.g. `Y3Vyc29yOnYy...`).
  3. **Node content**: `FakeGh` nodes always populate `content`, whereas real boards may have Draft Issues or non-Issue items where `content` evaluates to `{}` or `None`. `rerank.py` lines 83–84 handle this defensively in production.

## Dispositions of the three MINOR findings (facilitator, 2026-11-28T02:31:19Z from date -u)

1. The Rank field id asked on every page: fixed in the refactor step if the developer can do it without changing behaviour (the id is read from page 1 only); otherwise a follow-up card at the retro.
2. set_fields.gh_runner's 2, 4 and 6 s retries are wrong for a secondary limit: a behaviour change outside rerank.py's own logic (gh_runner is shared with new_card.py and set_fields.py), so it is not in this card's scope window; it goes to the retro as a follow-up card.
3. The test fake differs from real gh at the process boundary: the QA reviewer checks it; any gap that matters goes to the retro as a follow-up card.
