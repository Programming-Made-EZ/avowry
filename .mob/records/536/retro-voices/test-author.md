<!-- Card 536 retro voice, test-author: saved by the facilitator from the seat output in the read-only bundle retro536 (manifest .mob/records/536/retro536-bundle-manifest.md) -->
<!-- codex gpt-5.6-sol, ctx-536rv-codex -->

The contract held. The red record exposed 130 per-record log calls and an 1111-second check; the green record reduced that to one history pass, preserved current output—including renamed, staged-only, shallow-history, and annotated-tag behavior—and recorded quiet runs around 20 seconds. QA’s revert table then demanded BT1–BT3; the red record shows each test killing its assigned mutant, and the 33-test run passed. The gate was green, while `push-log.jsonl` supplies the live proof: the first post-card push took 59 seconds after earlier pushes took 1115–1629 seconds.

What failed was our boundary ordering and some record hygiene. B1 found that annotated-tag evidence crashes today’s check with a `ValueError`, contrary to the working assumption; slice Note 4 preserves it deliberately and assigns the defect to card 541. The gate initially printed card 467’s Python summary because a sed substitution missed the second filename; `gate-python-suite.md` corrects it to 1203 tests with the same 15 inherited failures. The facilitator also lost continuity three times to the Claude five-hour limit.

For the next similar card, I would put the QA mutation table and its requested boundary tests before the first production refactor. That should improve semantic confidence and reduce corrective loops; afterwards we should observe every material mutation already killed by a committed red test before green code begins.

Annotated-tag evidence must stop crashing while retaining correct tag/commit semantics — a new card  
Make the wall-clock characterization resilient to machine load while keeping structural call-count assertions primary — a new card  
Remove the unused frozen baseline file and constant left after live comparison replaced them — a new card  
Gate scripts must verify that every embedded card identifier matches the current card before execution — a new card  
The three facilitator limit stops need no code follow-up — none: external session limits only

**Keep.** The test-author seat found the annotated-tag defect, corrected a false behavioral premise with a real attempt, and supplied the three boundary tests that made the refactor’s semantic edges observable.
