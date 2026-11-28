SIGN-OFF

<!-- Card 462 QA review: claude opus, claude-opus-5-5, ctx-462q, fresh. Read-only on ~/projects/wt-462 (branch card-462, HEAD b9b546d, clean tree); range 5ee00ba..HEAD -- scripts tests. Written 2026-11-28T02:39:59Z (from date -u). Mutation runs were made on a scratch copy of scripts/board, scripts/home_paths.py and the two test files in a temp directory outside the repository; no gh, network, git write or real-board call. -->

## What was checked

- `python -m unittest tests.test_rerank_462 tests.board.test_board_newcard` in the worktree: Ran 21 tests, OK.
- Pre-card rerank.py (5ee00ba) against the HEAD tests on the scratch copy: test_rerank_462 FAILED (failures=9), the same 9 as red-record.md; RerankTests OK (the old fake still serves the old calls, so its 17-line change is additive).
- The refactor's claim that QUERY is byte-identical to 155e8bb's: confirmed (string compare).

## Criteria

1. A ranked item without a Card number: met. plan() raises `ranked item for issue #NNN has no Card number` (item id when there is no issue; rerank.py:100-103), main prints `ERROR: ...` and exits 2. With the refusal removed, both criterion-1 tests fail (test_plan_raises_value_error_naming_the_issue, test_main_prints_error_naming_the_issue_and_exits_non_zero). The two characterisation tests are declared in slice.md Amendment 1.
2. No card bodies in the board read: met. QUERY and PAGE_QUERY ask for item id, issue number and title, Status, Rank and Card number, plus the project id and Rank field id on page 1 only. Partial-work mutations caught: reading one page only (5 tests fail), `body` added to the query (fails), `body` added to page 2 only (fails), a `gh project view` call put back (fails).
3. Rate limit reported, not hidden: met. With a rate-limit message the read exits 1, the output names the rate limit, and no item-edit is made, in a dry run and an applied run. Mutations caught: no "written N of M" accounting (fails), continuing after a failed edit (fails), writing `item["rank"] = new_rank` back so the applied output differs from the dry run (fails).

Throwaway check through the real set_fields.gh_runner (subprocess.run replaced with a gh-shaped stub: exit 1, the JSON body on stdout, `gh: <message>` on stderr; time.sleep stubbed): a two-page read with an opaque base64 cursor ending in `=` is passed through verbatim; float Rank and Card number values (`3.0`) are handled; a primary rate limit on page 2, and a secondary limit (HTTP 403), each exit 1 with `ERROR: GitHub API rate limit hit while reading the board; nothing was written: gh: ...` and make no edit, dry or applied. That run also showed the page-2 call made 4 times (gh_runner's retries, MINOR 2 of the API review, already sent to the retro).

## Findings

- MINOR tests/test_rerank_462.py:60-66 (and tests/board/test_board_newcard.py:72-73): the fake ignores the query text, and _page (tests/test_rerank_462.py:42-45) returns the project id and Rank field id on every page. So no test pins PAGE_QUERY: on the scratch copy, `PAGE_QUERY = 'garbage {'` passes all 16 rerank tests, and so do sending QUERY on every page and reading the ids from the last page instead of the first (rerank.py:79). I read PAGE_QUERY (rerank.py:52): its braces balance, every declared variable ($owner, $project, $cursor) is used, and its node selection is the same as QUERY's, so I see no fault today. But a broken page-2 query would show up only on the real board (more than 100 items), never in a test. Suggested follow-up: the fake returns the ids only when the call's query includes them, and fails a page-2 call that does not carry the cursor or that asks for ids/body.
- MINOR tests/test_rerank_462.py:63-66: the paging runs over a synthetic cursor (`c1`, read back as a page index) and two pages only, and on the last page endCursor is None, where GitHub returns a real cursor. rerank.py passes endCursor through verbatim and stops on hasNextPage (rerank.py:93-96), so this hides nothing I could find. The throwaway run above confirmed a base64 cursor with `=` works.
- MINOR (MINOR 3, fake vs real gh) tests/test_rerank_462.py:16, 61-62, 69: the fake raises RuntimeError itself, where real gh exits 1 and set_fields.gh_runner turns stderr into the RuntimeError (set_fields.py:54-55). Real `gh api graphql` writes `gh: API rate limit exceeded for user ID N.` to stderr (the fake's `GraphQL: ...` prefix is the `gh project` commands' format, the one errors-seen.txt recorded) and the response JSON to stdout. Real `gh project item-edit` prints `Edited item "..."` to stdout, where the fake returns "". Each of these still contains "rate limit" or is ignored by rerank.py, so no gap hides a real failure. Two things the tests do not cover: (a) graphql_error fails every call, so a rate limit on page 2 is never tested (it worked in my throwaway run); (b) any call other than api graphql and item-edit returns "" (tests/test_rerank_462.py:71), so a body read through another command, for example `gh issue list --json body`, would not be caught by the no-body test, which only looks at graphql calls (tests/test_rerank_462.py:155-156).
- MINOR scripts/board/rerank.py:73-74: the read's rate-limit wrapper (`... nothing was written: ...`) is not pinned. With it removed, the tests still pass, because the raw gh message already contains "rate limit". Criterion 3 is still met by the raw message; only the "nothing was written" wording is untested.
- MINOR scripts/board/rerank.py:125-126 and :132: the "no project id or Rank field" refusal and the " (GitHub API rate limit)" note on a failed edit are untested; with the check removed, all tests pass. Both lie outside the three criteria.
- MINOR scripts/board/rerank.py:41: the query also asks for the issue title, which criterion 2's list ("only for item id, issue number, Status, Rank and Card number") does not name. It is small, the architect note specified it, and the docstring says so (rerank.py:6). rerank.py never uses the title: it is stored at rerank.py:90 and never read. Either drop it or note the deviation at the retro.
- MINOR scripts/board/rerank.py:6: since the refactor, the docstring's "one paged `gh api graphql` query ... also yields the project id and the Rank field id" is slightly inaccurate. Later pages send PAGE_QUERY, without the ids.
- MINOR tests/test_rerank_462.py:118 and :210: the exit codes are only asserted non-zero. A ValueError returning 1 instead of 2 passes. The card asks only for non-zero, so this is noted, not a defect.

## Old RerankTests fake (tests/board/test_board_newcard.py)

17 lines added, 0 removed (git diff 5ee00ba..HEAD); no assertion, test name or expected order changed. The new graphql_board() builds the nodes from the same self.items that item-edit updates (floats, which rerank.py's _number handles), and takes the Rank field id from FIELDS. So test_no_delete_and_only_rank_is_written still checks that the written field id is F_rank, now taken from the graphql read. No assertion was weakened. The old project view, field-list and item-list branches remain, so these five tests would also pass against the old read. They do not guard criterion 2; test_rerank_462 does.

## Error messages, exit codes, output

- A ranked item with no Card number: `ERROR: ranked item for issue #422 has no Card number`, exit 2. A read rate limit: `ERROR: GitHub API rate limit hit while reading the board; nothing was written: <gh message>`, exit 1. Mid-apply: `ERROR: failed after writing N of M changes[ (GitHub API rate limit)]: <gh message>`, exit 1. Dry run: `would: (NNN) rank old -> new`. Applied: `applied: (NNN) rank old -> new`, with the same lines, because the in-memory rank write-back was removed. No other caller reads the item rank after rerank() (apply_value_verdicts.py:214 ignores the return value).

## What I could not check

- Real gh and GitHub behaviour was not run (forbidden). The gh output shapes above (stderr `gh: <message>`, exit 1, JSON body on stdout, item-edit's `Edited item` line) come from my own knowledge of gh, not from a live call or a URL. That real GitHub returns a non-null endCursor on the last page is also from my own knowledge.
- PAGE_QUERY and QUERY were checked by reading and by counting braces only. No GraphQL parser is installed (graphql-core is missing), and no schema validation was possible offline.
- That the project owner resolves as an organization comes only from errors-seen.txt item 3 (light-query.graphql worked live with `organization(login: ...)`). I did not verify it myself.
- NewCardTests in tests/board/test_board_newcard.py could not run on the scratch copy, because they need scripts/check-story-persona.py. In the worktree all 10 tests passed. The gate (dotnet) and the other suites (test_apply_value_verdicts, test_live_docs_266) were not run by me.

## Dispositions of the QA MINOR findings (facilitator, 2026-11-28T02:43:06Z from date -u)

- No test pins the page-2 query, the ids read from page 1 only, or a rate limit on a later page; the fake ignores the query text: one follow-up card at the retro (a fake that checks the query text, serves the ids only on page 1 and fails a rate limit on page 2), as QA suggests.
- The query also asks for the issue title, which criterion 2's list leaves out: put to the product manager at sign-off (accept as harmless and amend the slice, or refuse and send back to the developer).
- The docstring line still says one paged query yields the ids: a follow-up for the same card as the first item (a one-line text fix).
- The read's "nothing was written" wording and the missing-id refusal and rate-limit note on a failed edit are untested: part of the same follow-up card.
- Exit codes are checked only as non-zero, which is what the card asks: no change (recorded).
- The remaining MINOR findings concern removing the read's rate-limit wrapper and the missing-id check passing all tests: part of the same follow-up card.
