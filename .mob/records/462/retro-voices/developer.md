<!-- Retro voice: claude-sonnet-5-5, ctx-462rd. Time read from date -u: Sat Nov 28 03:36:39 UTC 2026 (when read). -->

# Card 462 retro voice: developer (green, refactor)

## 1. What held and what failed

Held:
- Green changed only scripts/board/rerank.py and took tests.test_rerank_462 from 9 failures to Ran 11, OK (green-record.md). The red's per-test failure messages (red-record.md) told me which behaviour each change had to satisfy.
- The red caught the dry/applied difference. test_dry_run_and_applied_run_print_the_same_planned_changes failed because the old rerank() wrote item["rank"] = new_rank back after each edit, so an applied run would print a different old -> new line than a dry run. Removing the write-back fixed it. QA's mutation (putting the write-back back) failed that test (review.md), so the test does guard it.
- The refactor was small and behaviour-preserving. QUERY is byte-identical to 155e8bb's, confirmed by QA. Ran 21 tests OK before and after (green-record.md, Refactor).

Failed:
- Green broke five older RerankTests in tests/board/test_board_newcard.py. Their FakeGH served only project view, field-list and item-list, which criterion 2 removes. The red's "Existing rerank tests: Ran 10, OK" was true only before green, and nobody ran those tests against the planned change first. I may not edit tests, so it went back through the facilitator to the test author. It was fixed at 9ddfcf7, but the seat was resumed without a launch row (coach WARN AC-063).
- The refactor's first-page-only ids left the docstring wrong. rerank.py:6 still says one paged query yields the project id and Rank field id, but PAGE_QUERY omits them. QA also showed PAGE_QUERY = 'garbage {' passes all 16 tests, so my refactor of page 2 is unguarded. I changed code no test pins.
- API review MINOR 2: set_fields.gh_runner retries at 2, 4 and 6 s, which is wrong for a secondary limit (QA's throwaway run saw the page-2 call made 4 times). I left it out of scope as told, because the runner is shared with new_card.py and set_fields.py. It is a real defect that stays live.

## 2. Process improvement

Before green starts, the facilitator greps for other tests and callers that use the code about to change (here, every fake that serves rerank's gh calls). The result goes in the green brief as a named list, with a decision on who updates those fakes.
- Outcome it should improve: no green step breaks older tests by surprise, and no seat is resumed off the record to repair them.
- How to observe it: the next green-record shows the older suites that reference the changed module passing before and after, or names the fake change as planned in the red record. No "needs a decision" line appears after green, and each seat use has its own launch row.

## 3. Follow-ups

- One card: the fake checks the query text, serves ids on page 1 only, fails a rate limit on page 2, and pins the "nothing was written" wording.
- gh_runner: stop retrying at 2/4/6 s on a rate limit (shared by new_card.py, set_fields.py and rerank.py).
- rerank.py:6 docstring: say that only the first page asks for the ids.
- rerank.py never uses the title it reads (rerank.py:90); drop it or keep it as accepted.
- The missing-id refusal and the "(GitHub API rate limit)" note on a failed edit have no test.

## 4. Keep or drop

Keep. Green and refactor need a role that cannot touch tests, and this card needed it: the five-test break was reported rather than quietly patched. Keep it with the pre-green caller check from section 2, so that I report fewer surprises.
