<!-- Retro voice of the test author (red): claude-sonnet-5-5, ctx-462rt, fresh; time read from `date -u`: 2026-11-28T03:35:59Z (when read). Read-only on the 462 records and the two test files. -->

# Card 462 retro: the test author (red)

## 1. What held and what failed

Held:
- The red failed for the right reasons. red-record.md lists 9 failures, each naming the criterion's own gap (KeyError(None) instead of a ValueError naming #422; no graphql read; no write accounting). QA reran the tests against the pre-card rerank.py and got the same 9 (review.md), and its 14 partial-work reverts were each caught.
- Fakes only, no gh or network call; the old RerankTests fake changed by 17 added lines, none removed (review.md confirms no assertion weakened).

Failed:
- Two tests were born green. test_board_without_such_item_plans_as_before and test_unranked_item_without_card_number_does_not_stop_the_plan passed at red. They were declared only in slice.md Amendment 1, after the red (coach WARN AC-059). A passing test at red is a decision about the slice; I made it in the test file and not in the slice first.
- No Given/When/Then comments on the 11 tests at first (coach FAIL AC-058, TEAM_WORKING_AGREEMENT.md line 88). Repaired in 7d2b784. I did not reread the agreement before writing.
- The old RerankTests fake was changed after green. Green broke five old tests (green-record.md) because red never ran the existing rerank tests against a read that criterion 2 removes. I should have predicted it at red. The change went to my seat as a resume, not a new launch row (coach WARN AC-063).
- CRLF line endings: my first commit (b69b303) wrote tests/test_rerank_462.py with CRLF; 9ddfcf7 renormalised it to LF, a 478-line diff hiding no content change. A first write of test_board_newcard.py also became CRLF and was restored (red-record.md). Cause: my write tool defaulted to CRLF on this machine and I did not check.
- My fake is the gap QA found: it ignores query text, serves the ids on every page, fails every call on a rate limit, uses synthetic cursors (review.md MINOR 1-3). PAGE_QUERY = 'garbage {' passes all 16 rerank tests.

## 2. One process improvement

Before the red is committed, I list every existing test that touches the module or the calls the card removes, run it against a stub of the new behaviour, and record the list and the declared passing-at-red tests in slice.md, along with a check of line endings (git diff --stat should show only my lines).
Outcome it should improve: the red lands complete, so green never has to ask for a test change and the coach finds no after-the-fact declaration.
Observed afterwards: the next card's slice.md names its characterisation tests and affected old tests with a time before the red commit, green-record.md has no "tests may not be changed" report, and the red commit's diff stat shows no whole-file rewrites.

## 3. Follow-ups my role sees

- A fake that checks the query text: ids only on page 1, no body, and a page-2 call that lacks the cursor fails.
- A test that pins PAGE_QUERY (the page-2 query), so a broken one fails.
- A test that the ids come from page 1 only (not the last page).
- A rate limit on page 2, modelled as gh does (exit 1, stderr), not a RuntimeError from the fake.
- Tests for the untested messages: "nothing was written", the missing-id refusal, the " (GitHub API rate limit)" note on a failed edit.
- Assert the exit codes (2 for a refused plan, 1 for a rate limit), not only non-zero, if the card allows.
- The no-body test also covers calls other than api graphql (for example gh issue list --json body).
- A write check for LF in the repository's test files before commit.

## 4. Keep or drop

Keep. The role produced the 9 exact failures that let QA and the PM verify each criterion by mutation, and it caught nothing that green or QA would have caught cheaper. Its failures were procedural (late declaration, missing comments, CRLF, unrun old tests), each fixable by the step in section 2, and a separate seat for the red is what made QA's reverts meaningful.
