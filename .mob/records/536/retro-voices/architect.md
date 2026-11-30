<!-- Card 536 retro voice, architect: saved by the facilitator from the seat's reply (claude claude-sonnet-5-5 as a recorded override after cursor's launch failed), read-only in the bundle retro536 (manifest .mob/records/536/retro536-bundle-manifest.md) -->
<!-- claude claude-sonnet-5-5, ctx-536rv-claude -->

# Card 536 retro: architect's voice

## 1. What held and what failed

**Held**
- The goal was met. Every push before the card took 1115 to 1629 s; the first after it took 59 s (2028144), and those after 58 to 67 s (push-log.jsonl). The one failed push after the fix (23b04a8, rc 1) was refused for a stale MOB.md: the check doing its job.
- Today's output was kept: the live comparison with main's check on the same checkout gives identical output and exit code (pm-signoff.md, criterion 1); the check takes about 19 s; call counts are pinned by CallCountTests, EvidenceCallCountTests and test_worktree_log_calls_stay_at_a_fixed_number.
- QA's revert tables did their job: R1, R5 and D3 passed all tests on the first table; BT1 to BT3 were asked for, and the re-run on 60f2e19 failed each on exactly its own test (review.md).
- The first green's data drove the scope change: git log calls from 130 to 1 and the time from 1177 s to 186.7 s, the rest in evidence reads, which justified Amendment 1.

**Failed or weak**
- My contract table missed the evidence reads: the slice scoped only how the records' first commits are read, so criterion 1 needed a second cycle and Amendment 1. The merge-base, show and rev-parse calls were in check_records all along; I should have profiled the whole function before fixing the scope.
- The Cap lines first summed to six against the limit of three (Correction 1, from the coach).
- The annotated-tag departure was found late (coach WARN AC-262; B1 found the crash, Note 4; card 541): "peel a tag" was not a row in the contract table.
- The gate log printed card 467's suite summary (a sed slip), corrected in gate-python-suite.md (1203 tests, the same 15 failures by name); the retro-pushed comparison's expectation was stale (gate.md).
- The 30 s test is load-sensitive (33.0 s once under load, QA M7).
- QA accepted limits: M1 (R2, R7, R8), M3 (S3), M5 (0201.json), M6 (empty or newline evidence values), M8 (the unused baseline file).

## 2. One process improvement

Before the red, the slice's contract table is built from a profile of the whole function, not from the one call the card names: for a "make X faster" card, measure the function and list each external call by name and count, and each value type it can receive (an annotated tag, a missing object, an author date), before fixing the scope window and the caps.
- Outcome to improve: a card about time does not need a scope amendment, a second green or a late boundary test to meet its own criterion.
- Observed afterwards: no slice amendment widens its scope window; no departure from today's behaviour appears in a coach WARN after the green; the profile output is committed with the slice.

## 3. Follow-ups

- An annotated tag cited as evidence reports a clean result instead of today's ValueError: card 541.
- A failing rev-list (CalledProcessError) ends with a message instead of a traceback (slice Note 2): a new card.
- The 30 s wall-clock test made robust to load (QA M7), for example the faster of two runs with both durations in the message: a new card.
- The retro-pushed comparison expects what origin lacks: none: it is the facilitator's scratch script, not repository code.
- Tests for R2, R7, R8, S3 and M5: none: QA rated them MINOR and no behaviour depends on them.
- The unused baseline file and constant (M8): none: dead code, removed at the next touch of that test file.
- Gate scripts written whole with the file tool: none: the rule is already adopted and recorded.

## 4. Should the architect stay?

Keep. The contract tables were what QA and the test author worked from and made the one-pass design checkable; kept on condition of the section 2 improvement.
