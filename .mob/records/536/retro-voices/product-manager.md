<!-- Card 536 retro voice, product-manager: saved by the facilitator from the seat output in the read-only bundle retro536 (manifest .mob/records/536/retro536-bundle-manifest.md) -->
<!-- agy gemini-3.8-flash-medium, ctx-536rv-agy -->

## 1. What held and what failed, with the record that shows it

### What held
- **Push-on-commit practicality held**: Push times dropped from 1115–1629 s down to 58–67 s (first post-merge push took 59 s), fulfilling the story's consumer value. Record: `push-log.jsonl` (lines 1–58 vs lines 60–106).
- **All three acceptance criteria held**: Criterion 1 (single log pass, output parity, under 30 s on quiet runs at 19.0 s), Criterion 2 (renamed records keep their first commit and date via `--follow`), and Criterion 3 (staged records and shallow history preserve reporting without traceback) were fully met. Record: `pm-signoff.md` (lines 5–10) and `green-record.md` (lines 104–107).
- **Output parity and test suite integrity held**: Compilers (344/344), acceptance suite (1583/1583), board tests (123/123), and the full Python suite (1203 tests, with identical 15 pre-existing failures matching card 467) passed. Record: `gate.md` (lines 5, 22–29) and `gate-python-suite.md` (lines 21–25).
- **Mutation defense and structural verification held**: All 25 QA mutation rules were killed (18 covered, including BT1–BT3) or accounted for (3 guarded, 4 minor), verifying determinism beyond wall-clock assertions. Record: `review.md` (lines 173–175).

### What failed
- **Initial card scope and cycle cap failed**: Slicing assumed first-commit walks were the sole bottleneck, but per-seat evidence reads (`merge-base`, `show`, `rev-parse`) consumed 169 s of 186.7 s, causing the first green cycle to fail the 30 s bound (205 s). Record: `green-record.md` (lines 3, 12–19) and `slice.md` (Amendment 1, lines 23–27).
- **Cycle cap calculation failed**: The slice initially allocated six cycles across criteria, violating the agreement limit of three total. Record: `slice.md` (Correction 1, lines 31–39).
- **Wall-clock test robustness failed under load**: The 30 s check failed once at 33.0 s under concurrent machine load. Record: `green-record.md` (line 77) and `review.md` (lines 59–62, M7).
- **Frozen baseline comparison failed on branch progress**: `test_worktree_check_output_and_exit_code_equal_the_baseline` broke when branch commits increased MOB.md staleness, requiring an in-flight rewrite to live comparison with main. Record: `red-record.md` (lines 127, 138) and `slice.md` (Note 4, lines 66–68).
- **Gate script templating failed via sed slip**: The facilitator created `gate536.sh` using `sed` without `/g`, causing the gate log to print card 467's suite summary instead of 536's. Record: `gate.md` (lines 7–9) and `gate-python-suite.md` (lines 26–28).
- **Pre-push connection reliability failed**: Pushes exited 141 due to GitHub SSH connection drops during 21-minute hook executions before the optimization landed. Record: `push-log.jsonl` (lines 20, 22, 46).
- **Facilitator continuity failed across token windows**: The facilitator was halted three times by Claude 5-hour rate limits during card execution. Record: `push-log.jsonl` (line 61).
- **Annotated tag evidence handling failed**: An annotated tag cited as evidence crashed the legacy check with `ValueError` on tag headers; parity was preserved deliberately while logging the defect. Record: `slice.md` (Note 4, line 66) and `red-record.md` (lines 110–116).

## 2. Process improvement
- **Improvement**: Require an empirical git call-breakdown profile across the entire command execution path during initial card slicing before locking the scope window and acceptance caps.
- **Outcome it should improve**: Prevent mid-flight scope widening amendments and emergency cycle-cap corrections on performance-optimization cards.
- **How observed afterwards**: On the next performance card, the initial slice will cover all dominant latency contributors in its first cycle without requiring an in-flight scope amendment or decider re-ruling.

## 3. Follow-ups
- Fix annotated tag evidence date parsing to eliminate the `ValueError` crash preserved under Note 4 (filed as card 541): a new card.
- Remove orphaned `tests/mob_process_536_baseline.txt` and `BASELINE` constant left after switching to live comparison (M8): a new card.
- Catch `CalledProcessError` on batch git calls in `run_check` to eliminate unhandled tracebacks on subprocess failure (Note 2): a new card.
- Update the gate script's `retro-pushed` assertion to evaluate only what origin actually lacks instead of stale unpushed ranges: a new card.
- Make the 30-second wall-clock test resilient against transient host load spikes (M7): none: deterministic call-count tests already guard the structure.
- Add test coverage for command non-zero exit handling with stdin inputs (S3 / M3): none: unreachable under standard git repository operation.

## 4. Role retention
- **Keep**: The Product Manager must stay on the task force for similar cards to safeguard consumer value—holding firm on critical performance criteria when technical hurdles arise (rejecting temptations to relax the 30 s bound) and ensuring unexpected defects (such as the annotated tag crash) are cleanly sequestered into follow-up cards rather than causing scope creep.
