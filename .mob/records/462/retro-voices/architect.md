<!-- Retro voice of the architect (agy gemini-3.8-flash-medium, ctx-462ra, read-only on the bundle in retro-bundle-manifest.md); saved 2026-11-28T03:35:02Z from date -u; the account path in agy's links was removed. -->

# Retrospective: Card 462 Task Force — Architect Voice

**Role:** Architect ([`agy`](task-force.md#L14), read-only seat on committed bundle [`architect-bundle-manifest.md`](architect-bundle-manifest.md))

---

### 1. What Held and What Failed

#### What Held
* **Explicit refusal contract on uncarded items:** Deciding that [`plan()`](rerank.py#L99-L116) raises a `ValueError` naming the issue number (handled by `main()` with exit code 2) held cleanly across red, green, and reviews, halting execution before any state mutation without `KeyError: None` or `ERROR: None` ([`architect.md#L11-L16`](architect.md#L11-L16), [`red-record.md#L5-L6`](red-record.md#L5-L6), [`review.md#L13`](review.md#L13), [`signoff.md#L9`](signoff.md#L9)).
* **Single lightweight GraphQL query replacing CLI commands:** Fetching `projectV2.id` and `field(name: "Rank")` in the board query successfully eliminated calls to `gh project view` and `gh project field-list`, removing the secondary rate limits and owner-resolution errors ([`architect.md#L22-L43`](architect.md#L22-L43), [`api-review.md#L11-L15`](api-review.md#L11-L15)).
* **Pre-apply zero-write isolation and mid-apply write accounting:** Reading and planning entirely before mutating, paired with tracking `written` counts upon mid-apply errors, guaranteed atomic aborts and accurate failure reporting ([`architect.md#L59-L68`](architect.md#L59-L68), [`review.md#L15`](review.md#L15), [`signoff.md#L11`](signoff.md#L11)).
* **Elimination of in-memory rank mutation:** Removing `item["rank"] = new_rank` ensured that `--apply` and dry runs print identical planned change output ([`architect.md#L69-L71`](architect.md#L69-L71), [`green-record.md#L10`](green-record.md#L10)).

#### What Failed
* **Redundant field querying across pagination pages:** The design specified a single `QUERY` requesting the Rank field ID on every page even though it was extracted on page 1 only ([`architect.md#L22-L43`](architect.md#L22-L43)), requiring a separate refactor cycle to split `QUERY` and `PAGE_QUERY` ([`api-review.md#L40-L43`](api-review.md#L40-L43), [`green-record.md#L29-L30`](green-record.md#L29-L30)).
* **Specification drift on the `title` field:** The design included `content { number title }` ([`architect.md#L33`](architect.md#L33)), which was stored but never read ([`rerank.py#L90`](rerank.py#L90)), exceeding Criterion 2's strict field list and causing friction during QA and PM acceptance ([`slice.md#L5`](slice.md#L5), [`review.md#L26`](review.md#L26), [`signoff.md#L15-L24`](signoff.md#L15-L24)).
* **Under-specified test fakes contract:** The architect's test fake specification omitted query string assertion, realistic opaque cursor simulation, and page-2 rate limits ([`architect.md#L75-L87`](architect.md#L75-L87)), allowing synthetic fakes that leave `PAGE_QUERY` unpinned ([`review.md#L21`](review.md#L21), [`signoff.md#L31-L37`](signoff.md#L31-L37)).
* **Unanticipated breakage of existing test suites:** The design replaced CLI calls with GraphQL without auditing existing callers, causing 5 tests in [`tests/board/test_board_newcard.py`](red-record.md#L23-L26) to fail on green and requiring an out-of-flow test author resumption ([`green-record.md#L15-L22`](green-record.md#L15-L22)).

---

### 2. Process Improvement for the Next Similar Card

* **Improvement:** Require an upfront **Caller and Test Fake Audit** in the architect's design note whenever modifying module I/O contracts or CLI dependencies.
* **Outcome to Improve & Observation:** Prevents downstream test failures in un-scoped test suites and eliminates out-of-band test author resumes during the green phase. Observed afterwards in [`green-record.md`](green-record.md) when existing suites pass on the first developer run without requiring mid-cycle fake updates, facilitator triage, or seat re-runs.

---

### 3. Follow-ups Seen by the Architect Role

* **Test gap:** [`FakeGh`](review.md#L21) does not assert GraphQL query string contents, allowing malformed `PAGE_QUERY` syntax to pass undetected.
* **Test gap:** The fake returns project and field IDs across all pagination pages, leaving page-1-only extraction logic unpinned.
* **Test gap:** Rate limits occurring on pagination pages after page 1 are never exercised by the test suite.
* **Defect:** [`rerank.py#L90`](rerank.py#L90) requests and stores `Issue.title`, which is never read by [`plan()`](rerank.py#L99-L116) and deviates from Criterion 2.
* **Named limit:** [`set_fields.gh_runner`](api-review.md#L44-L46) applies fixed 2s/4s/6s retries that are ineffective for primary quota reset and counter-productive for secondary limits.
* **Defect:** The module docstring in [`rerank.py#L6-L7`](rerank.py#L6-L7) inaccurately states that one paged query yields project and field IDs on all pages.
* **Test gap:** Read rate-limit wrapper phrasing (`"nothing was written"`) and missing-ID safety guards remain unasserted by tests.

---

### 4. Role Recommendation for the Next Similar Card

**Keep.** 
The architect role resolved fundamental ambiguities prior to test authorship—establishing the refusal contract on uncarded items, replacing multi-command CLI pipelines with a single lightweight GraphQL query, and designing the transactional zero-write boundary. Without an upfront architect, test authors and developers on cards touching GitHub GraphQL schemas or board integrity risk building incompatible abstractions or duplicating round-trip mutations.
