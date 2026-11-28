
## Green (ctx-462g)

Read from date -u at write time: 2026-11-28T02:13:16Z.

Changed only scripts/board/rerank.py (in ~/projects/wt-462, branch card-462):
- plan(): a ranked item with no Card number raises ValueError "ranked item for issue #NNN has no Card number" (item id if no issue); unranked items without a card are still ignored.
- New read_board(): paged `gh api graphql` (first 100, cursor), no body field, yields items plus project id and Rank field id; replaces project item-list, view and field-list.
- A rate-limit failure on the read is re-raised naming "GitHub API rate limit ... nothing was written".
- rerank(): reads and plans everything before the first write; a failed item-edit raises "failed after writing N of M changes". The in-memory item["rank"] update after each write was removed so an applied run prints the same old -> new lines as a dry run.
- Module docstring updated only where it describes the read.

Before: tests.test_rerank_462: Ran 11, FAILED (9 failures, per brief).
After: tests.test_rerank_462: Ran 11, OK.
tests.board.test_board_newcard: before change OK; after: Ran 10, FAILED (failures=5), all five in RerankTests. Cause: its FakeGH serves only project view/field-list/item-list and raises on "api graphql", so any rerank read fails. This conflicts with the card (item-list is to be replaced) and tests may not be changed by green; needs a decision (update those five fakes to serve api graphql).
tests.test_apply_value_verdicts (uses rerank only through a fake): see run in report.

## The old RerankTests fake (coach WARN AC-063; written 2026-11-28T02:18:30Z from date -u)

- Who decided: the facilitator, after the green seat (ctx-462g) reported that the five RerankTests in tests/board/test_board_newcard.py failed because their fake served only the calls criterion 2 removes. The developer may not change tests, so the change went to the test author role (ctx-462r, resumed in the same context), limited to the fake: no assertion, test name or expected order changed (committed 9ddfcf7, before the green 155e8bb).
- Launch rows: the test author seat ctx-462r was resumed twice (the Given/When/Then repair and this fake update) without a new seat-use launch row; its one launch row is from the red. A resume of a seat in the same context is recorded here instead; a resumed seat gets its own launch row from now on.
- Other suites that reference rerank, run on card-462 at 2026-11-28T02:17:16Z (from date -u, with the green in place): test_apply_value_verdicts: Ran 35 tests in 0.104s OK ; test_live_docs_266: Ran 17 tests in 36.505s FAILED (failures=6)  (the 6 failures are the older ones of card #447; 0 of its messages name rerank).
