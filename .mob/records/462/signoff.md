SIGN-OFF

<!-- Card 462 acceptance sign-off: agy gemini-3.8-flash-medium, ctx-462pm, read-only on the bundle in pm-bundle-manifest.md; saved 2026-11-28T02:50:32Z from date -u; the account path in agy's file links was removed. From the bundle: the criteria, code, tests and reviews. From the facilitator's records, not checked by the seat: the 21 OK test run and that the gate follows. -->

### Criterion-to-Test Table

| Criterion | Tests | Evidence |
| :--- | :--- | :--- |
| **1. Ranked item without a Card number**<br>`rerank.plan()` places the cards and keeps relative order, or stops with an error naming its issue number; never `KeyError: None` or `ERROR: None`. | • `test_plan_raises_value_error_naming_the_issue`<br>• `test_main_prints_error_naming_the_issue_and_exits_non_zero`<br>• `test_unranked_item_without_card_number_does_not_stop_the_plan`<br>• `test_board_without_such_item_plans_as_before` | In [`rerank.py:100-103`](rerank.py#L100-L103), `plan()` inspects every item; if an item has a Rank but no Card number, it raises `ValueError` explicitly identifying the issue (`ranked item for issue #NNN has no Card number`) or item ID. [`main()`](rerank.py#L147-L149) catches `ValueError`, prints `ERROR: ...`, and exits with code 2. Partial work verified: removing this check causes both criterion 1 tests to fail. Unranked items missing a card number are preserved without halting (characterisation tests declared in `slice.md` Amendment 1). |
| **2. Board read asks only for required fields, never card bodies**<br>Asks only for item id, issue number, Status, Rank and Card number, never card bodies; a test fails if it asks for bodies. | • `test_dry_run_reads_the_board_with_paged_api_graphql_and_no_body`<br>• `test_no_project_item_list_view_or_field_list_call`<br>• `test_printed_changes_match_plan`<br>• `test_apply_writes_each_change_with_ids_from_the_graphql_read` | [`rerank.py:33-52`](rerank.py#L33-L52) queries GraphQL items connection using `first: 100` and extracts scalar/select fields (`id`, `content.number`, `content.title`, `status`, `rank`, `card`). Card `body` is never queried on `Issue` or `DraftIssue`. Project ID and Rank field ID are queried on page 1 (`QUERY`) and omitted on later pages (`PAGE_QUERY`). Partial work verified: adding `body` to `QUERY` or page 2 fails `test_dry_run_reads_the_board_with_paged_api_graphql_and_no_body`; reading only one page fails 5 tests; restoring old `gh project view`/`item-list`/`field-list` commands fails `test_no_project_item_list_view_or_field_list_call`. |
| **3. Rate-limit failure handling and execution consistency**<br>Rate limit exits non-zero naming the rate limit and writes no Rank; dry run and applied run print identical planned changes. | • `test_rate_limit_on_the_board_read_names_it_and_writes_nothing`<br>• `test_failure_on_second_edit_stops_and_says_how_many_were_written`<br>• `test_dry_run_and_applied_run_print_the_same_planned_changes` | In [`rerank.py:59-60`](rerank.py#L59-L60) and [`rerank.py:73-75`](rerank.py#L73-L75), rate-limit exceptions during `read_board()` raise `RuntimeError("GitHub API rate limit hit while reading the board; nothing was written: ...")` and exit 1 with zero writes made. In [`rerank.py:127-134`](rerank.py#L127-L134), mid-apply errors halt further edits and report written counts (`failed after writing N of M changes`). Removing in-memory mutation (`item["rank"] = new_rank`) guarantees dry and applied runs print identical planned changes. Partial work verified: omitting write accounting fails `test_failure_on_second_edit_stops_and_says_how_many_were_written`; continuing after failure fails `test_failure_on_second_edit_stops_and_says_how_many_were_written`; rank write-back fails `test_dry_run_and_applied_run_print_the_same_planned_changes`. |

---

### Decision on the `title` Field

**Verdict: ACCEPTED as harmless.**

**Rationale:**
1. **Zero Impact on Query Cost & Rate Limits:** GitHub computes GraphQL query cost based on connection depth and returned nodes, not scalar string fields. Requesting `title` alongside `number` under `Issue` adds 0 points to query complexity and introduces no risk of secondary rate limiting or backend throttling.
2. **Payload Weight:** Unlike `Issue.body` (which can span megabytes of markdown text and was the root cause of previous backend timeouts), `title` is a short scalar string (typically tens of characters), preserving the lightweight nature of the query.
3. **Negative Constraint Preserved:** The essential constraint of Criterion 2—"never the card bodies"—is strictly maintained. Neither `Issue.body` nor `DraftIssue.body` is requested.
4. **Architectural Alignment:** The issue title was explicitly specified in the architect's note and documented in the module docstring ([`rerank.py:6`](rerank.py#L6)). While parsed into the item dictionary ([`rerank.py:90`](rerank.py#L90)), it remains passive and does not interfere with ranking or planning logic. The deviation from Criterion 2's literal list will be recorded as an amended slice detail at the retro.

---

### Named Limits Accepted (Follow-up Dispositions)

The following minor findings and limits documented in [`review.md`](review.md) and [`api-review.md`](api-review.md) are accepted for Card 462 sign-off, with work tracked for retro follow-up cards:

1. **Test Fake Fidelity & Query String Pinning (`test_rerank_462.py`):**
   - `FakeGh` does not assert query text; `PAGE_QUERY` syntax, page-2 variables, and cursor passing are not strictly pinned by the fake.
   - `FakeGh` serves project and Rank field IDs on all pages rather than page 1 only.
   - `FakeGh` simulates pagination using synthetic cursors (`c1`) and returns `endCursor: None` on the last page rather than opaque base64 tokens.
   - `FakeGh` raises `RuntimeError` internally rather than modeling process boundary mechanics (`gh` CLI exit 1 and stderr emission converted by `set_fields.gh_runner`).
   - Rate limit on page 2 is not exercised by tests (the fake fails immediately on page 1).
   - *Disposition:* Accepted; assigned to a retro follow-up card to strengthen fake assertions and multi-page query validation.
2. **Shared Runner Retry Semantics (`set_fields.gh_runner`):**
   - The 2s, 4s, 6s retry loop in `set_fields.gh_runner` is ineffective for primary hourly limits and inappropriate for secondary rate limits (which require 60s+ cooldowns).
   - *Disposition:* Accepted; `gh_runner` is shared infrastructure outside Card 462's scope window (`rerank.py` lightweight queries eliminate secondary limit triggers in practice). Assigned to a retro follow-up card.
3. **Untested Wrapper Text & Docstring Imprecision:**
   - The wrapper phrasing `"nothing was written"` on read rate limits ([`rerank.py:74`](rerank.py#L74)), missing-ID refusal ([`rerank.py:126`](rerank.py#L126)), and `" (GitHub API rate limit)"` write annotations ([`rerank.py:132`](rerank.py#L132)) are not explicitly asserted by tests.
   - Docstring in [`rerank.py:6`](rerank.py#L6) states that one paged query yields the IDs, whereas `PAGE_QUERY` omits them on subsequent pages.
   - *Disposition:* Accepted; bundled into the retro documentation/test follow-up card.

---

### What Could Not Be Checked

1. **Live GitHub / Network Calls:** No real `gh` CLI invocations or live GitHub API network requests were made (strictly prohibited in this seat; all verification relies on offline code inspection, test fixtures, and reviewer logs).
2. **GraphQL AST / Schema Validation:** `QUERY` and `PAGE_QUERY` were validated by code inspection, variable checks, and brace-counting only; no GraphQL AST parser or live GitHub Projects v2 schema validator was available offline.
3. **Organization Resolution:** That the board owner resolves as an organization node in GraphQL is accepted based on repository history (`errors-seen.txt`), not live verification.
4. **Facilitator's Unchecked Facts:**
   - The test run result of 21 passing tests (`test_rerank_462` and `test_board_newcard`) on `card-462` (HEAD `b9b546d`).
   - The downstream .NET gate execution (`dotnet build src/Avowry.Cli` and `dotnet test Avowry.sln --filter "Status!=Pending"`), which runs subsequent to acceptance sign-off.
5. **Other Repository Test Suites:** Full test suites outside the slice scope (e.g. `test_apply_value_verdicts`, `test_live_docs_266`) were not executed in this environment.
