<!-- claude-sonnet-5-5, ctx-463rt; time read from `date -u`: 2026-11-28T10:00:13Z -->
# Retro voice: test author (red), card 463

## 1. What held and what failed

Held:
- The red was clean. red-record.md: 10 new tests, every one failed by assertion, each with a Given/When/Then comment naming its criterion. Nine of the ten failed for one cause, the missing script (`scripts/check-retro-followups.py does not exist yet`); the tenth failed on the missing checklist line. That is a real red, but it proves the tests reach the script, not that they pin its rules. The ten failures shared one cause, so they could not tell a good test from a weak one.
- Before/after runs of `tests.test_mob_process` and `loop_checklists.py` were recorded as the slice asked (D304); nothing regressed.
- No characterisation test was needed at the red, as slice.md planned.

Failed:
- QA's revert table (review.md) found nine reverts that passed every test: I2, I3, N4, N5, D4, D5, D6, A5, X5, all in code a criterion depends on. A red that fails only because nothing exists cannot show that, and I did not run reverts myself before handing over, because there was no code to revert.
- The fix came late. The 8 boundary tests were added after the green and after QA, declared up front in slice Amendment 1 (which kept the "declared before written" rule from TWA line 88). They passed on arrival, as declared, so the revert table in red-record.md ("Boundary tests", I2 to X5, scratch copy, 18 of 18 before and after) is their only proof. That table is the proof they pin something; passing alone shows nothing.
- Cost: an extra round trip (review, amendment, second red seat ctx-463r2) for boundaries I could have listed at the first red from the criteria text ("#id", "at least 3 words", "dated", "each failing file and line").

## 2. One process improvement

When a criterion names a boundary, a shape or a precedence, the red lists it in red-record.md as a pair (passing side and failing side, or each source alone and in conflict) before handing over, and the green reverts each one on a scratch copy and records which test failed. Outcome it should improve: fewer reverts surviving until QA. Observed afterwards: in the next similar card's review.md revert table, count the "passed all" rows in code a criterion depends on, and check whether the boundary tests are in the first red commit instead of an amendment.

## 3. Follow-ups from my role

- N6: a test that `none because ...` (no colon) is refused (review.md, sent to a follow-up card).
- S2: a synthetic fixture with a bad bullet under the next `##` section, so section end does not rest on real retros.
- A #id mentioned in prose, silent skips and tracebacks: no test yet (named in Amendment 1 as going to follow-up cards).
- The refactor's six-fixture byte-identity claim was not rerun by QA (review.md); a characterisation test would make it repeatable.
- Fixture helper `retro()` is private to this file; the next retro checker will want it shared.

## 4. Keep or drop

Keep. The red caught nothing wrong by itself, but it fixed the interface and the exact output lines (file:line, exit codes) before code existed, and the green passed 10 of 10 first time. The gap above is a process fix (item 2), not a reason to drop the seat; without it the tests would have been written after the code and shaped by it.
