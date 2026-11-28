<!-- claude-sonnet-5-5, ctx-466rd; time read from `date -u` when this was written: 2026-11-28T13:01:07Z -->
# Card 466 retro voice: developer (green, refactor)

## 1. What held and what failed

Held:
- Green: 13 of 13 tests passed on the first run (green-record.md, Runs). The import-by-path reuse left scripts/check-retro-followups.py untouched, and tests.test_retro_followups_463 stayed OK (104 tests with tests.test_mob_process).
- Refactor: a fixture-by-fixture byte comparison (green-record.md, Refactor, 27 runs, 26 identical, 1 identical apart from traceback paths) showed the behaviour was preserved. It also caught my own slip: a "\n" in the join was written as a real newline, a SyntaxError in 27 of 27 runs, fixed before the commit. The 22 tests would also have caught it, but the byte comparison caught it first and said why.
- QA revert table before the refactor (review.md) found 24 passed-all mutations and the boundary tests B1 to B9 closed the criterion-bearing ones, so the refactor ran against a stronger net.

Failed:
- The green passed 13 of 13, yet its checklist line swapped the template's evidence ("the tally in the retro") for the script. The tests did not see it; loop_checklists.py did (green-record.md, first Runs list, one NEW problem). The design's exact line 12 (architect.md, section 6) was the cause, and I reported it instead of fixing it. The facilitator decided to keep the template's evidence ("Evidence: `scripts/check-retro-pick.py` and the tally in the retro."), recorded under "Green fix". Cost: one extra step and one extra QA wait. The external checker was right, and the 13 tests alone were a false green.
- Coach FAIL AC-099: the architect, red and green ran with no coach verdict between them (ac-099-repair.md). My green launched on a probe not taken for it. That was the facilitator's reading of D308, but my seat started without a verdict and I did not ask for one.

## 2. One process improvement for the next similar card

Run the repository's outside-the-tests checkers (here loop_checklists.py, and the other old-failure baselines the slice lists) on the architect's exact text before the green is seated, and record the result in the slice. The outcome to improve: a green's first run adds no finding that its tests cannot see, and no facilitator decision is needed to repair the design's own line. Observed afterwards: the green record's first Runs list shows only the baseline findings, with no "NEW" line and no "Green fix" section for a design-line cause.

## 3. Follow-ups my role sees

- Nothing guards the import reuse (M50): a refactor could inline CUTOFF_DATE and still pass; carried by a new card.
- No test holds "the tally in the retro" on checklist line 12 (M52); only an outside tool does; carried by a new card.
- The refactor's fixture-and-cmp harness was a throwaway in a temp folder; a small kept script would make the next refactor repeatable; carried by a new card.
- architect.md section 6 still shows the line the green fix changed; carried by none: review.md follow-up 8 already names it and the green fix record holds the final line.
- The gate script ran the retro-pick check twice; carried by none: both runs exit 0 and gate.md already records it.

## 4. Keep or drop

Keep, for the next similar small-checker card. The fresh-context green and the separate refactor step each caught something the other would have missed (the checklist swap, the newline slip), and the roles stay cheap on a card this size. Keep it on the condition that the green is seated only after the coach's verdict for the step before it (AC-099).
