<!-- Retro voice of the GitHub API specialist (agy gemini-3.8-flash-medium, ctx-462rs, read-only on the bundle in retro-bundle-manifest.md); saved 2026-11-28T03:35:02Z from date -u; the account path in agy's links was removed. -->

# Retro Voice: GitHub API Specialist (Card 462)

### 1. What Held and What Failed

* **Held: Lightweight GraphQL query and zero card bodies.** Replacing REST endpoints (`gh project item-list`, `view`, `field-list`) with a single connection query asking only for scalar/select fields ([`rerank.py`](rerank.py#L33-L52)) kept query cost at ~1–2 points per page (~4–8 points total), preventing the 1+ MB payloads and backend secondary rate limits that broke card 201.
  * *Record:* [`api-review.md#L9-L15`](api-review.md#L9-L15), [`review.md#L14`](review.md#L14), [`signoff.md#L10`](signoff.md#L10).
* **Held: Pre-write planning and zero-write guarantee.** All pages are read and planned before any mutation runs; rate-limit exceptions during read abort before any `item-edit` call, and partial writes accurately track and report written counts.
  * *Record:* [`api-review.md#L20-L23`](api-review.md#L20-L23), [`review.md#L15`](review.md#L15), [`signoff.md#L11`](signoff.md#L11).
* **Held: Review-driven query optimization.** Flagging the redundant fetching of `Rank` field ID across subsequent pages in the green step led to splitting `QUERY` and `PAGE_QUERY` in refactoring.
  * *Record:* [`api-review.md#L40-L42`](api-review.md#L40-L42), [`green-record.md#L28-L29`](green-record.md#L28-L29), [`rerank.py#L28-L53`](rerank.py#L28-L53).
* **Failed: First API specialist seat (`ctx-462api`) reached for external URLs.** The first seat run was aborted and refused when the model attempted web access in headless mode, requiring an amended prompt with explicit read-only constraints.
  * *Record:* [`api-bundle-manifest.md#L14`](api-bundle-manifest.md#L14), [`api-review.md#L3`](api-review.md#L3).
* **Failed: Low-fidelity test fakes disconnected from real API process boundaries.** `FakeGh` raised internal `RuntimeError` instances and parsed synthetic cursors (`c1`), ignoring query text entirely and leaving `PAGE_QUERY` completely unpinned against real GitHub GraphQL syntax.
  * *Record:* [`api-review.md#L48-L53`](api-review.md#L48-L53), [`review.md#L21-L23`](review.md#L21-L23).
* **Failed: Ineffective and hazardous backoff in shared runner.** `set_fields.gh_runner` retries with 2s, 4s, 6s delays, which fail to handle hourly primary limit resets and violate GitHub's mandatory 60s+ cooldown rules for secondary rate limits.
  * *Record:* [`api-review.md#L24-L27`](api-review.md#L24-L27), [`review.md#L17`](review.md#L17).

---

### 2. Process Improvement

* **Proposal:** Shift domain API specialist review before the red step to define the test fake contract and query validation assertions (none: no existing Decider covers API fake contracts prior to red).
* **Targeted Outcome:** Prevents test suites from passing on broken queries (such as unpinned multi-page GraphQL strings) and ensures test fakes faithfully replicate GitHub API error shapes and pagination tokens.
* **How Observed:** In the red step record ([`red-record.md`](red-record.md)), test fakes assert query strings and simulate CLI stderr/exit code mechanics rather than relying on synthetic in-memory exceptions, and existing caller test suites are verified without mid-cycle breakage.

---

### 3. Follow-ups Seen by This Role

* **Defect:** `scripts/board/set_fields.py:54-55` retry loop uses 2s/4s/6s intervals that violate GitHub secondary rate-limit cooldown requirements and fail to wait for hourly quota resets.
* **Test Gap:** `tests/test_rerank_462.py:60-66` `FakeGh` ignores GraphQL query text, allowing malformed `PAGE_QUERY` syntax or invalid pagination variables to pass without error.
* **Test Gap:** `tests/test_rerank_462.py` never exercises rate-limit failure on page 2+ or handles opaque base64 cursor strings.
* **Named Limit:** [`rerank.py#L41`](rerank.py#L41) requests `Issue.title` despite Criterion 2 omitting it; while cost-neutral, the field is parsed and never consumed.
* **Named Limit:** [`rerank.py#L6`](rerank.py#L6) docstring incorrectly states that one query yields project and Rank field IDs, whereas `PAGE_QUERY` omits them on subsequent pages.

---

### 4. Task Force Role Recommendation

* **Recommendation: Keep.**
* **Reason:** Generalist coding and QA seats repeatedly overlook GitHub-specific operational contracts—including the critical divergence between primary hourly quotas and secondary concurrency limits, GraphQL point-cost heuristics, and CLI process boundary behavior. Retaining this role ensures board automation tooling avoids backend throttling and silent query failures, though its involvement should occur before red rather than after green.
