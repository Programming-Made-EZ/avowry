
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
