<!-- Retro voice of the product manager (agy gemini-3.8-flash-medium, ctx-462rp, read-only on the bundle in retro-bundle-manifest.md); saved 2026-11-28T03:35:02Z from date -u; the account path in agy's links was removed. -->

# Retro: Product Manager (Acceptance Sign-Off) — Card 462

### 1. What Held and What Failed

* **What Held:**
  * **Objective acceptance verification before the gate:** All three acceptance criteria in [`slice.md`](slice.md#L3-L7) were demonstrated by concrete, automated test evidence with verified failure-on-partial-work mutations before releasing to the gate ([`signoff.md#L7-L12`](signoff.md#L7-L12), [`review.md#L11-L16`](review.md#L11-L16)).
  * **Pragmatic scope adjudication of harmless variance:** When QA flagged that the GraphQL query included `Issue.title` ([`rerank.py#L41`](rerank.py#L41)), which was not in Criterion 2's explicit field list ([`review.md#L26,L48`](review.md#L26)), the PM role evaluated consumer impact, query cost (0 points), and payload weight, accepting it without rejecting the build or stalling progress ([`signoff.md#L15-L24`](signoff.md#L15-L24)).
  * **Zero-write safety and dry-run parity:** Atomic upfront planning in [`rerank()`](rerank.py#L119-L135) and removing in-memory rank mutations preserved board integrity and guaranteed byte-for-byte output parity between dry runs and applied runs ([`signoff.md#L11`](signoff.md#L11), [`gate.md#L18-L20`](gate.md#L18-L20)).

* **What Failed:**
  * **Undeclared characterisation tests during Red:** Two passing characterisation tests were introduced in Red without kickoff slice declaration, requiring a mid-flight amendment under coach warning ([`slice.md#L16-L19`](slice.md#L16-L19), [`red-record.md#L15,L20`](red-record.md#L15-L20)).
  * **Existing test harness breakage during Green:** Replacing the board read broke 5 existing tests in `tests/board/test_board_newcard.py` because their test fakes served only deprecated commands, forcing an out-of-order resume back to the test author ([`green-record.md#L15,L18-L22`](green-record.md#L15-L22)).
  * **Query pinning and test-fake fidelity gaps:** The test fake in `tests/test_rerank_462.py` ignored query string contents and served project IDs on all pages, allowing invalid query strings (`PAGE_QUERY = 'garbage {'`) to pass tests and forcing acceptance of unpinned queries as named limits ([`review.md#L21-L23`](review.md#L21-L23), [`signoff.md#L31-L37`](signoff.md#L31-L37)).

---

### 2. One Process Improvement

* **Improvement:** Require that any card replacing a CLI or external query interface specifies explicit payload/query inspection in the Red fake contract, and identifies existing repository fakes requiring migration before Red begins.
* **Outcome to Improve:** Test fake fidelity and unbroken cross-seat flow during Red/Green.
* **How Observed Afterwards:** In subsequent sign-off records, the criterion-to-test table shows automated test failures when invalid query strings or unexpected fields are sent, with zero out-of-order seat resumes caused by existing test harnesses failing during Green.

---

### 3. Follow-ups Seen by Product Manager

1. **Test gap:** Strengthen `FakeGh` in `tests/test_rerank_462.py` to assert query string text, validate `PAGE_QUERY` cursor handling, and return project/field IDs on page 1 only.
2. **Test gap:** Model realistic CLI process boundaries in `FakeGh` (exit code 1 and stderr formatting) and add test coverage for rate limits encountered on page 2+.
3. **Named limit:** Update shared retry logic in [`set_fields.gh_runner`](rerank.py#L17) to replace short 2s/4s/6s retries with backoff appropriate for secondary rate limits (>60s).
4. **Test gap:** Add test coverage for untested defensive logic in [`rerank.py`](rerank.py): read rate-limit wrapper wording, missing-ID refusals, and mid-apply rate-limit annotations.
5. **Defect (docs):** Update [`rerank.py`](rerank.py#L6) module docstring to reflect that project and field IDs are queried on page 1 only rather than across all pages.
6. **Spec discrepancy:** Amend board documentation for Criterion 2 to record that scalar `Issue.title` is retrieved alongside issue numbers.

---

### 4. Role Recommendation

* **Keep.**
* **Reason:** The Product Manager seat is necessary to independently validate that technical tests truly satisfy consumer acceptance criteria before acquiring the heavy gate lock, and critically to adjudicate harmless scope deviations (such as the addition of `title` to the query) without unnecessary rework while ensuring unverified limits are preserved as tracked follow-ups.
