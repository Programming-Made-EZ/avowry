# Card 467 slice (written 2026-11-28T16:59:48Z from date -u)

Criteria: the card's three (board/467-*.md): (1) in a temporary git repository with a committed retro and no note under .mob/records/rerank/, `python scripts/check-rerank-note.py --repo R` exits 1 naming the retro; after a note is committed in the same commit as the retro or a later one it exits 0; (2) a note committed before the newest retro's commit, and a note present in the working tree but not committed, each exit 1 saying "older than the retro" or "not committed"; clock and file times play no part; (3) the previous retro is the one whose newest commit is latest in history, and docs/mob/STARTUP.md section 5 says to run `python scripts/check-rerank-note.py --repo .` next to kickoff_check.py and stop when it exits 1, guarded by a test.

Cap: criterion 1, at most 2 cycles
Cap: criterion 2, at most 2 cycles
Cap: criterion 3, at most 2 cycles

Scope window: scripts/check-rerank-note.py (new), tests/test_rerank_note_467.py (new), docs/mob/STARTUP.md section 5 (one sentence). No change to mob-defaults (kickoff_check.py is not cleared for change; this check runs beside it).

Existing tests and callers of what changes (D304; searched at 2026-11-28T16:59:48Z with grep over scripts/, tests/, docs/mob/ and the mob-defaults folder):
- docs/mob/STARTUP.md is read by tests that guard the runbook (the red lists them by grep before writing tests) and by no script; the red runs those tests and tests.test_mob_process before and after.
- .mob/records/rerank/ is written by hand and by the retro records; no script reads it today.
- docs/retros/ is read by scripts/mob_process.py (tests/test_mob_process.py) and the three retro checkers (tests.test_retro_followups_463, tests.test_retro_pick_466, tests.test_retro_pushed_464); none changes.

D312 (a): the architect's design includes a contract table: for each git call, every outcome (each exit code and "anything else"), the stream and exact line, and the path form; the test author maps each row to a test before the red; the green record names any branch beyond the table. D310 (a): the facilitator runs the outside checker on any checked text the design gives before the red. D310 (b): the QA revert table runs on the green with its count line and is re-run on the refactor commit. D312 (b): seat outcome rows only from completion notices.

Characterisation tests: none are planned. Any test that passes before the green is declared here before the red is committed (TWA line 88).

Merge and gate (D296): main merged into card-467, the gate on its tip under the heavy lock (the CLI built first, then dotnet test Avowry.sln --filter "Status!=Pending", plus this card's tests, loop_checklists and the full Python suite; retro-pushed's lines compared with the expected list, D312 (c)), then a fast-forward. No push.

Next: the kickoff Decider D313, its proposal on its own line and verdict first, started by the facilitator after the coach's verdict on these records (AC-126).

## Note 1 (written 2026-11-28T17:41:02Z from date -u): what the design left loose, settled by the facilitator before the red, and the D310 (a) outside check

- `git rev-parse --show-toplevel`: git missing (the call cannot start) prints `git executable not found` on stderr, exit 1; exit 128 prints `<repo>: not a git repository`; any other nonzero exit prints `<repo>: cannot run git` on stderr, exit 1.
- The runbook sentence, exactly, as a new bullet directly after the first bullet of section 5 of docs/mob/STARTUP.md: - Run `python scripts/check-rerank-note.py --repo .` next to `kickoff_check.py` and stop when it exits 1.
- A tracked note with uncommitted edits counts by its last commit (git status shows it modified, not untracked or added); only an untracked (`??`) or added-but-uncommitted (`A `) note is "not committed". An uncommitted note makes the check exit 1 even when a committed note passes, as criterion 2 asks.
- D310 (a) outside check: no outside script or test reads docs/mob/STARTUP.md (a search of scripts/, tests/ and the mob-defaults folder at 2026-11-28T17:41:02Z finds none), so no outside checker applies; the card's own guard test will hold the sentence. The real .mob/records/rerank/ folder has 6 notes and none is uncommitted (git status --porcelain is empty), so the real kickoff is not blocked by the uncommitted-note rule.
- The seat-use outcome row for ctx-467a was read back from the file before this commit (AC-175 rule).

Next: the red, started by the facilitator seating the test author after the coach's verdict on this note (D308, D312, AC-099).

## Amendment 1 (written 2026-11-28T18:24:49Z from date -u): the boundary tests the QA review asked for, declared before they are written

The QA review's count line, quoted word for word (D310 (b)):

covered by new tests: Q06, Q07, Q15, Q16, Q17, Q18, Q19, Q47; guarded elsewhere: Q23 (by git itself: `merge-base --is-ancestor X X` exits 0, so the mutant is equivalent and the same-commit outcome stays held by test_note_committed_in_the_same_commit_as_the_retro_exits_0 and Q24); MINOR: Q02, Q03, Q05, Q13, Q14, Q26, Q27, Q28, Q33, Q41, Q42, Q46

Boundary tests B1 to B6, exactly as review.md gives them (each Given/When/Then and the mutations it must catch), are added by the test author in a fresh context before the refactor. They will pass on arrival, because the green code already behaves this way; that is by design (TEAM_WORKING_AGREEMENT.md line 88), and each is proven instead by the mutations it catches, recorded in the boundary-test record. They stay inside the scope window (tests/test_rerank_note_467.py only) and each criterion's Cap. B3, B4 and B5 reach three of the six other-exit rows that the red and green records called untested by choice: the QA review found them reachable with a real git (a damaged index, a removed tree object), so they are tested now; the other three (rev-parse with another nonzero exit, and both merge-base rows) stay untested by choice, as no portable way to reach them was found. The twelve MINOR rows go to the retro's follow-ups.

Next: boundary tests B1 to B6, started by the facilitator seating the test author after the coach's verdict on this amendment (D308, D310, AC-099).
