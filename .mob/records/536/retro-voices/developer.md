<!-- Card 536 retro voice, developer: saved by the facilitator from the seat output in the read-only bundle retro536 (manifest .mob/records/536/retro536-bundle-manifest.md) -->
<!-- grok grok-4.6, ctx-536rv-grok (its first line, a note on reading the files, left out) -->
## 1. What held and what failed

**Held.** The first-commit pass dropped git log from 130 calls / 1177 s to 1 call / ~15 s (`green-record.md`, first cycle). The second green batched evidence through one `cat-file --batch`; quiet `run_check` finished in 21.1 s, then 19.8 s and 19.0 s, with the 30 s test passing (`green-record.md`). Output and exit code stayed today’s (`red-record.md` characterisation; slice Note 4 live comparison). Rename, staged, and shallow reporting stayed today’s (`red-record.md`; BT1–BT3 in `review.md`). Ninety older tests stayed OK. QA signed off the green and the refactor (`review.md`). PM accepted all three criteria (`pm-signoff.md`). Gate GREEN (`gate.md`). First push after the card, sha 2028144, took 59 s through the hook; later successful pushes 58–67 s (`push-log.jsonl`). The annotated-tag ValueError was kept on purpose and filed as card 541 (slice Note 4).

**Failed.** The first green still took 205 s: evidence `merge-base` / `show` / `rev-parse` (~1586 calls, ~169 s) sat in the same function the 30 s bound measured (`green-record.md` blocker; slice Amendment 1). That second cycle sat past Correction 1’s cap of one. Note 2 assumed an annotated tag peels to its commit; the real attempt showed `git show %cI` of the tag raises ValueError and aborts the check (`red-record.md` B1). The second green peeled anyway (`green-record.md` branch 8); B1 failed on b1a9a69 and needed a green fix that restores today’s crash (59a3d04). The frozen baseline broke on MOB.md staleness once that green was committed (`red-record.md` B1). The 30 s test failed once at 33.0 s under load (`green-record.md`; `review.md` M7). The refactor note claimed the log pass moved before cat-file; both commits keep cat-file first (`green-record.md` facilitator correction). The gate log summarised card 467’s suite because sed missed the second `py467` (`gate.md`, `gate-python-suite.md`). The facilitator stopped three times on the Claude 5-hour limit (`push-log.jsonl` note on 2028144).

## 2. One process improvement

Before locking the slice’s scope window, time every git subcommand inside the function the criterion bounds, and put every subcommand that still spends that budget into the window.

**Outcome:** the first committed green meets the time bound, so the card stays inside its one-cycle cap.

**Observed afterwards:** the next similar card’s first green record shows the 30 s test already passing, and the slice has no Amendment 1 that widens scope after a blocked green.

## 3. Follow-ups

- Annotated tag cited as evidence still ends the check with ValueError — none: card 541 already owns that crash.
- A failing `rev-list` with CalledProcessError still traces out of `run_check` (slice Note 2) — a new card.
- Unused `tests/mob_process_536_baseline.txt` and BASELINE constant (Note 4, review M8) — a new card.
- The 30 s wall-clock test remains load-sensitive (review M7; one 33.0 s fail) — a new card.
- Failure-only rename/unfound/walk branches R2, R7, R8 stay unpinned (review M1) — none: they match today’s code and QA marked them MINOR.

## 4. Keep or drop

**Keep.** This seat reported the first-cycle blocker and waited for the slice to widen, then batched the evidence reads, restored today’s tag crash, and extracted helpers the revert table still killed. The next similar card is another check whose time bound spans more git calls than the first design named, and that is developer work.
