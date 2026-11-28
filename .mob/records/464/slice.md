# Card 464 slice (written 2026-11-28T13:40:27Z from date -u)

Criteria: the card's three (board/464-*.md): (1) in a temporary repository whose origin is a local bare repository, a committed retro exits 1 naming the retro and its commit before `git push origin main` and 0 after; the check reads refs/remotes/origin/main and runs no fetch, ls-remote or gh; (2) a retro pushed and then edited and committed again exits 1, and a repository with no origin remote or no refs/remotes/origin/main exits 1 with "cannot tell", never 0; (3) with no argument only retros dated 2026-11-27 or later are checked; checklists/done-retro.md gains the line "a retro is not complete until its commit is on origin/main" naming scripts/check-retro-pushed.py as Evidence:, guarded by a test.

Cap: criterion 1, at most 2 cycles
Cap: criterion 2, at most 2 cycles
Cap: criterion 3, at most 2 cycles

Scope window: scripts/check-retro-pushed.py (new), tests/test_retro_pushed_464.py (new), checklists/done-retro.md (one new line). The retro date and cutoff rules are reused from scripts/check-retro-followups.py by import, with no behaviour change to it. Under the push hold the real retros report "not pushed", which the card names as the check working, so no test expects the real folder to exit 0.

Existing tests and callers of what changes (D304; searched at 2026-11-28T13:40:27Z with grep over scripts/, tests/, checklists/ and the mob-defaults folder):
- checklists/done-retro.md is read by mob-defaults' loop_checklists.py (outside the repository, not changed) and guarded by tests/test_retro_followups_463.py and tests/test_retro_pick_466.py (each guards its own line); the red runs tests.test_retro_followups_463, tests.test_retro_pick_466 and loop_checklists before and after (baseline: 5 older decider.md problems).
- scripts/check-retro-followups.py is imported by scripts/check-retro-pick.py; if this card imports it too, nothing in it changes.
- docs/retros/ is read by scripts/mob_process.py (tests/test_mob_process.py); the red runs tests.test_mob_process before and after.

D310 (a): the facilitator runs loop_checklists.py on the architect's exact checklist line before the red is seated, and the gate runs loop_checklists.py with no new problem against the baseline. D310 (b): the QA revert table runs on the green before the refactor, ends with the count line, and its caught mutations are re-run on the refactor commit before the sign-off; the test author lists each boundary the design names before the red is committed.

Characterisation tests: none are planned. Any test that passes before the green is declared here before the red is committed (TWA line 88).

Merge and gate (D296): main merged into card-464, the gate on its tip under the heavy lock (the CLI built first, then dotnet test Avowry.sln --filter "Status!=Pending", plus this card's tests, loop_checklists and the full Python suite), then a fast-forward. No push.

## Note 1 (written 2026-11-28T14:24:19Z from date -u): the two output forms the design left open, settled by the facilitator before the red (coach note at AC-142)

- Cannot tell: always one line on stderr, `<file>:<commit>: cannot tell: <reason>`, where `<commit>` is the retro's newest commit when it is known and `-` when it is not (no commit yet, git missing, a path outside the repository). The five reasons are the design's: `git executable not found`, `path outside repository`, `no origin remote`, `no refs/remotes/origin/main`, `retro has no commit yet`.
- Pushed: always one line on stdout, `<file>:<commit>: pushed to origin/main` (not optional).
- Not pushed: one line on stderr, `<file>:<commit>: not reachable from origin/main`.

Next: the red, started by the facilitator seating the test author after the coach's verdict on this note (D308, D310, AC-099).

## Amendment 1 (written 2026-11-28T14:56:03Z from date -u): the boundary tests the QA review asked for, declared before they are written

The QA review's count line, quoted word for word (D310 (b)):

covered by new tests: M10, M11, M12, M18, M30, M50, M51, M56, M57, M62; guarded elsewhere: none (by nothing); MINOR: M05, M23, M25, M39

Boundary tests B1, B2 and B3, exactly as review.md gives them (each Given/When/Then and the mutations it must catch), are added by the test author in a fresh context before the refactor. They will pass on arrival, because the green code already behaves this way; that is by design (TEAM_WORKING_AGREEMENT.md line 88), and each is proven instead by the mutations it catches, recorded in the boundary-test record. They stay inside the scope window (tests/test_retro_pushed_464.py only) and each criterion's Cap. The four MINOR rows go to the retro's follow-ups.

Note 1 gains a sixth cannot-tell reason, the green's own: `cannot compare with refs/remotes/origin/main`, when `git merge-base --is-ancestor` exits with anything other than 0 or 1 (B1 pins it).

Seat-row correction: the QA seat's outcome row (ctx-464q) was logged at 571.5 s from an interim notice while the seat was still running; its real duration is 945.6 s, and the row is corrected in this commit.

Next: boundary tests B1 to B3, started by the facilitator seating the test author after the coach's verdict on this amendment (D308, D310, AC-099).
