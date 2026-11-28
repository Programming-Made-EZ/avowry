<!-- Retro voice of the QA reviewer: claude opus, claude-opus-5-5, ctx-462rq, fresh. Time read from `date -u`: Sat Nov 28 05:38:03 UTC 2026 (when read). Read-only on the 462 records, scripts/board/rerank.py and tests/test_rerank_462.py; this file is the only write. -->

# Card 462 retro voice: QA reviewer

## 1. What held and what failed

Held:
- The red is real. The pre-card rerank.py (5ee00ba) against the HEAD tests gave the same 9 failures as red-record.md (review.md, What was checked).
- Each criterion's core survived reverts: removing the refusal (criterion 1); reading one page, adding `body` to the query or to page 2 only, putting `gh project view` back (criterion 2); dropping the "written N of M" count, going on after a failed edit, putting `item["rank"] = new_rank` back (criterion 3). Every one failed a test (review.md, Criteria).
- No assertion was weakened in the old RerankTests fake: 17 lines added, 0 removed (review.md, Old RerankTests fake).
- The throwaway run through the real gh_runner found what the fake cannot show: an opaque base64 cursor passes, and a primary or secondary limit on page 2 exits 1 with no edit. It also showed the page-2 call made 4 times, which backs API MINOR 2 (review.md).

Failed:
- Several reverts passed every test. `PAGE_QUERY = 'garbage {'`, sending QUERY on every page, reading the ids from the last page instead of page 1, removing the read's rate-limit wrapper, and removing the missing-id refusal all passed (review.md, Findings). So the refactor's page-2 query (green-record.md, Refactor) is not covered by any test. A broken one would only show up on a real board with more than 100 items.
- The cause is the fake (tests/test_rerank_462.py:42-45, 60-66). It ignores the query text, serves the ids on every page, and fails every graphql call on a rate limit. The architect's fake spec had already left this open (architect.md), and I found it only after green.
- My own record is short. review.md describes the reverts in prose and never counts them. The figure of 14 caught appears only in the test-author voice, and the survivors are not listed in one place. A reader cannot check the count from my record.
- Some things I took on trust: the gh stderr and stdout shapes, a non-null endCursor on the last page, and the org owner (from errors-seen.txt). The queries were checked by counting braces only, with no parser. NewCardTests could not run on the scratch copy (review.md, What I could not check).
- I gave SIGN-OFF with the page-2 gap as a MINOR. Its follow-up card is still not filed by number in any record (review.md Dispositions, signoff.md Named Limits).

## 2. One process improvement

QA's review.md carries a revert table before its verdict. Each row gives the revert and its place in the code, then either the tests that failed it or "passed all". Any "passed all" revert in code that a criterion depends on gets one of two outcomes before SIGN-OFF: a test is added in the card, or a follow-up card is filed by number.
- Outcome it should improve: code that no test covers is found and decided while the card is open, not carried into the retro as prose.
- How to observe it: the next card's review.md has the table, and its counts match the retro voices that quote them. Every "passed all" row is followed by a test commit or a #id in signoff.md, and no retro voice finds an unfiled "follow-up card" from QA.

## 3. Follow-ups (none filed yet; each needs a #id)

- The fake checks the query text: ids only when asked, page 1 only, cursor required on page 2, a garbage PAGE_QUERY fails.
- A test that reading the ids from the last page instead of page 1 fails.
- A rate limit on page 2, modelled as gh does it (exit 1, `gh: ...` on stderr, through gh_runner), not as a RuntimeError raised by the fake.
- Pin the "nothing was written" wording, the missing-id refusal (rerank.py:125-126) and the " (GitHub API rate limit)" note (rerank.py:132).
- The no-body test also catches a body read by a command other than api graphql (tests/test_rerank_462.py:71).
- set_fields.gh_runner retries at 2, 4 and 6 s on a rate limit (the page-2 call ran 4 times). It is shared with new_card.py and set_fields.py.
- The rerank.py:6 docstring still says every page yields the ids.
- `title` is read and stored (rerank.py:90) but never used. Drop it, or record the PM's accepted amendment in slice.md.
- An offline GraphQL parse check (graphql-core) for QUERY and PAGE_QUERY in the board tests, if the card allows a dev dependency.

## 4. Keep or drop

Keep. Mine was the only seat that ran the code against reverts and against the real gh_runner. That is how the page-2 gap, the unpinned wrapper and the 4x retry came out. No other seat found them by reading. Keep the role, but move my fake-fidelity check to just after the red, and make the revert table from section 2 the record.
