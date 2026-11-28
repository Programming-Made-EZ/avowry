<!-- Retro voice of the QA reviewer: claude-opus-5-5, ctx-466rq, fresh; time read from `date -u` when this was started: 2026-11-28T13:03:58Z -->
# Card 466 retro voice: QA reviewer

## 1. What held and what failed

- Held: D308 part (a) worked. The revert table ran on the green fix d045107, before the refactor, and found 24 mutations that passed every test (review.md). 14 of them sat on code a criterion depends on, and B1 to B9 now catch all 14 (red-record.md, boundary tests: each B test failed on every mutation named for it). So the refactor c346ef9 ran against 22 tests instead of 13. Had the table run after the refactor, those 14 holes would have been there while the code was restructured.
- What it cost: the table itself took about 2 minutes (11:29:41Z to 11:31:42Z), and the seat about 9 (11:26:39Z to 11:35:11Z). The real cost was the step it added: Amendment 1, the coach's FAIL AC-106 on it and the correction (11:39Z to 11:49Z), then a test-author seat (11:43Z to 11:46Z) and one more coach wait. That is about 20 minutes and two seats, and I think it was worth it on a card this size.
- Held: the scratch-copy method left the worktree unchanged (review.md, Other checks). The card 462 and 463 retro edits were each one line and match their tally sections.
- Failed, partly in my record: review.md listed the 24 rows and gave a verdict for each, but it never stated the totals (14 covered by B tests, 2 guarded through the import, 8 MINOR). Amendment 1 recounted the rows, got them wrong ("nine", "the other 15"), and AC-106 followed (slice.md, Correction).
- Failed: nobody reviewed the refactor. task-force.md gives my seat "red, green and refactor", but after c346ef9 the only evidence that behaviour was kept is the developer's own byte comparison (green-record.md, Refactor). The PM could not run anything (signoff.md, What Could Not Be Checked).
- Failed, and my table missed it: loop_checklists.py, the only check that holds M52's text, is not run by the gate (gate.md has no such line). So nothing on main keeps "the tally in the retro".

## 2. One process improvement for the next similar card

The QA revert table ends with a count line in a set form: "covered by new tests: <ids>; guarded elsewhere: <ids> (by what); MINOR: <ids>". Any slice amendment quotes that line word for word instead of recounting. The QA seat also re-runs the killed rows on the refactor commit before the sign-off. Outcomes to improve: the amendment's counts match the review with no correction needed, and a refactor is checked by someone other than its author. How we would see it afterwards: the next card's slice amendment holds the review's line unchanged and has no "Correction" paragraph from the coach, and review.md has a short "on the refactor" table that names the refactor's commit.

## 3. Follow-ups my role sees

- Guard tests for the import reuse (M50) and for checklist line 12's "the tally in the retro" (M52), in one card: a new card.
- Tests for the bare-D fallback (M09) and a Decider on a second body line (M49): a new card (the same as the guard card above).
- A missing INDEX.md is reported as every Decider "not found" (M28): a new card.
- No non-author re-ran the mutations on the refactor commit c346ef9: none: process item, carried by section 2.
- Heading case and end anchor untested (M02, M03): none: not in any criterion.
- architect.md section 6 differs from the merged line 12: none: green-record.md records the final line.

Settled from review.md:
- M52 needs a card. It is the green's own regression (green-record.md, first Runs). The only thing that guards it is outside the repository and is not in the gate, and a single assertion in the existing checklist guard test would hold it. The PM's "enforced by external loop_checklists tool" is true only when someone runs that tool by hand.
- M12/M13 ("counted") needs no card: none: criterion 1's Then defines the tally as "<n> of <m>", and the card's Not-in-this-card line limits tally judging to n at most m. Requiring "counted" would be a new rule, so it goes to a Decider first and does not belong in a test card. The mutation broke one test only through its message text, and all three real retros already write "counted".

## 4. Keep or drop

Keep. The non-author revert table on the green found 14 holes that the red, the green and the PM did not see. On the next card the seat should also cover the refactor commit, or the task force should stop listing the refactor as reviewed.
