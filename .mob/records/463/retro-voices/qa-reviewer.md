<!-- claude-opus-5-5, ctx-463rq (fresh); time read from `date -u` when this file was started: 2026-11-28T10:02:59Z -->
# Card 463 retro voice: QA reviewer

I held the review seat as ctx-463q. This voice comes from the records listed in the brief and from the script and tests as they stand. It does not rely on memory of the review.

## 1. What held and what failed

Held:
- The revert table (D304, card 462's pick) worked here. review.md ran 45 reverts on a scratch copy. 29 failed a test. 16 passed all, and 9 of those (I2, I3, N4, N5, D4 to D6, A5, X5) sat in code a criterion depends on. The 10 green tests and the PM's mapping alone would not have shown that. The table turned into action: slice.md Amendment 1 declared four boundary groups before they were written. red-record.md "Boundary tests" then re-ran the same nine reverts, and each one now fails a named test (18 of 18 before and after). The rows I judged not needed (S4, N7, B2, E4, X3, A4) and the rows sent to follow-up cards (N6, S2) were each given a reason, so a reader can check every row of the table.
- signoff.md carried the table's evidence column into the PM's criterion-to-test mapping, and gate.md is green for this card (the 15 Python failures are card #447's, by name).

Failed:
- The table came too late to be cheap. The review started at 08:51Z, after the green and after the refactor (08:47Z). So the boundary tests came after the refactor they should have protected, and each one cost an amendment and a second red seat (ctx-463r2).
- My table ran on the refactored file only. I did not re-run the refactor's six-fixture byte-identity claim (review.md, "Not checked"). The developer's voice says that comparison caught a `\b` slip the tests missed. The slip is not in any file, so the review cannot vouch for it.
- Retro-voices/architect.md writes every follow-up as `none: to be filed by facilitator during retro re-rank`, and five of five pass `REASONED_NONE` (3+ words). That is a deferral written as a "reasoned none", and the checker cannot tell them apart. Finding 4 caught the prose `#id` weakness but not this one.

## 2. One process improvement for the next similar card

Run the QA revert table on the green commit, before the refactor seat starts, and give any boundary tests it asks for to the test author before the refactor. The refactor would then run against the full test set, and QA's final pass would only diff the refactor against the green.
- Outcome it should improve: surviving reverts get turned into tests while the code is still at its first shape, so no test has to be added after a refactor it should have guarded.
- How observed afterwards: in the next card's records, review.md's revert range ends at the green commit. Any slice amendment carries a time before the refactor's first command. The refactor record's before and after runs list the boundary tests by name.

## 3. Follow-ups my role sees (to be filed by the facilitator; no #id yet)

- A `none:` reason that only defers filing ("to be filed ...") should be refused, or flagged, as not being a reason (seen in retro-voices/architect.md).
- Anchor the `#id` to the end of the line or after a colon so a prose mention passes no longer (review.md finding 4).
- Report skipped undated retros and a missing docs/retros/ folder on stderr instead of exiting 0 silently (finding 5).
- Print `<file>: <reason>` for a missing or non-UTF-8 path instead of a traceback (finding 6).
- Pin the colon after `none` with a test (row N6) and the section end with a synthetic fixture (row S2).
- Make the refactor's old-versus-new comparison a committed, repeatable check so QA can re-run it.

## 4. Keep or drop my role for the next similar card

Keep. This card's tests passed 10 of 10 at the green, and only the non-author revert table showed that nine rules in criterion code were unpinned. It also fed Amendment 1 and the PM's evidence column. Next time the seat should move earlier, onto the green and before the refactor, as in section 2.
