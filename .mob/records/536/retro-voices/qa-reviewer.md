<!-- Card 536 retro voice, qa-reviewer: saved by the facilitator from the seat output in the read-only bundle retro536 (manifest .mob/records/536/retro536-bundle-manifest.md) -->
<!-- muse default, ctx-536rv-muse -->

# QA retro — card 536

## 1. What held and what failed

**Held**
- Same answer, one pass: the live main-vs-new comparison, fixed call counts, and the quiet ~19–20 s runs held through the green and the refactor — [green-record.md](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/green-record.md), [review.md](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/review.md) (SIGN-OFF on efbf462, 33 tests OK), [pm-signoff.md](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/pm-signoff.md) (all three criteria pass), [gate.md](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/gate.md) (GREEN).
- The point of the card landed in production: pushes before took 1115–1629 s; the first push after took 59 s — [push-log.jsonl](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/push-log.jsonl).
- Boundary discipline after the fact: BT1–BT3 each kill exactly their mutant (R1, R5, D3) and nothing else — [review.md](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/review.md), [red-record.md](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/red-record.md).

**Failed**
- The first green was honestly BLOCKED: the `--follow` pass alone left 186.7 s of per-evidence `merge-base`/`show`/`rev-parse` calls, forcing the scope widening and blowing the cap accounting (six caps written where three are allowed) — [green-record.md](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/green-record.md), [slice.md](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/slice.md) (Amendment 1, Correction 1).
- An annotated tag cited as evidence crashes today's check with a single `ValueError` line; we preserved that byte-for-byte on purpose and filed the defect separately — [slice.md](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/slice.md) (Notes 3–4), [red-record.md](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/red-record.md) (B1).
- My revert table's first pass let R1, R5, and D3 survive, so boundary tests had to be written after the green instead of before the refactor — [review.md](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/review.md).
- The gate log printed card 467's Python-suite summary: the gate script was derived with a `sed` slip (no `g` flag), reading `py467.txt` instead of `py536.txt`; the real suite was 1203 tests with the same 15 older failures — [gate.md](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/gate.md), [gate-python-suite.md](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/gate-python-suite.md).
- The 30 s wall-clock test is load-sensitive (33.0 s under load vs ~19.8 s quiet); the deterministic call-count tests, not the clock, pin the structural fix — [review.md](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/review.md) (M7).
- Continuity failed three times to the Claude 5-hour limit; the 59 s note itself was written late because of the third stop — [push-log.jsonl](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/push-log.jsonl).

## 2. One process improvement for the next similar card

Freeze the revert table before any refactor commit: every mutant that survives the green gets its boundary test written and green first, and only then does refactoring start. This should improve the outcome that refactoring is verified against already-pinned behaviour rather than reopening coverage afterwards. It would be observed afterwards in the next card's review record: the refactor re-run would show the same covered / guarded / MINOR split as the green run, with no new boundary tests asked for after the refactor.

## 3. Follow-ups

- Fix the annotated-tag evidence crash so the check reports instead of aborting on the `ValueError` line — a new card
- Make the 30 s timing test robust to machine load while keeping the push log as the live measure — a new card
- Rewrite the retro-pushed gate comparison to expect what origin lacks, not the stale push-hold expectation — a new card
- Remove the now-unused baseline file and `BASELINE` constant left behind by the live-comparison change — a new card
- Failure-only branches R2, R7, R8 and the stdin non-zero-exit branch S3 stay unpinned — none: they match today's behaviour by reading
- The `0201.json` record-name edge (M5) stays as is — none: the mob never writes that form

## 4. Should QA stay on the task force?

Keep. The revert table is what turned "same answer" from a claim into evidence: it caught the surviving rename, deleted-record, and committer-date mutants, forced BT1–BT3, and re-verified the refactor row by row — [review.md](/C:/Users/<user>/AppData/Local/Temp/avowry-fac/retro536/review.md).
