<!-- Retro voice: test author (red), claude-sonnet-5-5, ctx-466rt; time read from `date -u` when this file was written: 2026-11-28T12:58:14Z -->
# Card 466 retro voice: test author (red)

## 1. What held and what failed

- Held: the red's 13 tests failed for one cause, the thing not being built yet. 12 failed with "scripts/check-retro-pick.py does not exist yet" and 1 because the checklist line was unchanged (red-record.md). No test passed early and no characterisation test was needed (slice.md).
- Held: D308 moved QA's revert table onto the green, before the refactor. It found 24 mutations that passed every test (review.md), and it asked for nine boundary tests B1 to B9 (each with Given/When/Then and the mutations it kills) before the refactor started.
- Held: the nine were declared in slice.md Amendment 1 before I wrote them, as the agreement (line 88) asks. They were born green on purpose. Each was proven by mutations instead: the revert table in red-record.md shows every B test failed on every mutation named for it (14 mutations; baseline 22 OK). The worktree was never mutated, and the refactor ran after.
- Failed: Amendment 1's counts were wrong. It said "nine are on code a criterion depends on" and "the other 15 passed-all rows". The nine tests cover 14 rows, and 10 are not covered (2 guarded by the 463 tests, 8 left as MINOR findings). The coach gave FAIL AC-106 (with WARN AC-104). The correction in slice.md says the cause was the facilitator reading only the first lines of the verdict.
- Failed earlier, outside my seat: the coach FAIL AC-099 (ac-099-repair.md), where a seat was launched without waiting for the verdict. My tests were not affected.
- Weak spot in my own red: nothing in it probed the edges of the regexes (section end, prefix, case, text-versus-number compare). QA found those, not I.

## 2. One process improvement for the next similar card

Before the red is committed, the test author lists the boundary of every regex and comparison the architect's design names (where a section ends, prefix versus whole match, case, number versus text, the default path) and writes one test for each, or says in the red record why not. Outcome it should improve: the QA revert table on the green finds few surviving mutations on code a criterion depends on, so boundary tests stop being a separate amendment after the green. Observed afterwards by reading the next card's review.md: which passed-all rows sit on code a criterion depends on, and whether an amendment like Amendment 1 was needed at all, compared with this card's 9 tests added afterwards.

## 3. Follow-ups my role sees

- A guard test that the script imports the 463 reader and has no "2026-11-27" literal (M50). Carry: a new card.
- A test that checklist line 12 keeps "the tally in the retro" (M52, today only loop_checklists.py outside the repository guards it). Carry: a new card.
- Tests for the bare "D296" fallback, the tally position, and a Decider on a second body line (M09, M12, M13, M49). Carry: a new card.
- A clearer message when INDEX.md is missing (M28), and tests for the heading's case and end anchor (M02, M03). Carry: a new card.
- The design note (architect.md section 6) still lacks the evidence text restored in the green fix. Carry: none: the signoff already records it as accepted.
- My revert method (scratch copy, mutation by hand) is manual and unrecorded as a script. Carry: a new card.

## 4. Keep or drop my role

Keep. The red fixed the criteria as running tests and kept the green honest about what it had to build, and I was the seat that could write the nine boundary tests in a fresh context without having written the green. The role should move the boundary work earlier (item 2), not be dropped.
