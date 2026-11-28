# Card 463 slice (written 2026-11-28T07:09:48Z from date -u)

Criteria: the card's three (board/463-*.md): (1) each follow-up line is a #id or a reasoned none; an empty section, a bare none and a line with neither are each refused naming the line; (2) with no argument, only retros dated 2026-11-27 or later are checked, and the real folder passes; (3) checklists/done-retro.md carries the line, with the checker as Evidence:.

Cap: criterion 1, at most 2 cycles
Cap: criterion 2, at most 2 cycles
Cap: criterion 3, at most 2 cycles

Scope window: scripts/check-retro-followups.py (new), tests/test_retro_followups_463.py (new), checklists/done-retro.md (one line). Not mob-defaults, not scripts/mob_process.py, no hook.

Existing tests and callers of what changes (D304; searched at 2026-11-28T07:09:48Z with grep over scripts/, tests/ and the mob-defaults folder):
- checklists/done-retro.md is read by mob-defaults' loop_checklists.py (outside the repository, not changed; Dispatch has not cleared mob-defaults). The new line keeps the file's existing line format so that reader still parses it; the test author runs loop_checklists.py on the repository before the red and after the green and records both.
- docs/retros/ is read by scripts/mob_process.py (retro_cards and the record checks; tests/test_mob_process.py) and by tests/test_rename_196.py and test_rename_197.py; this card changes no retro and none of them, but the red runs tests/test_mob_process.py before and after.
- Retros dated 2026-11-27 or later today: docs/retros/card-201-2026-11-27.md and card-462-2026-11-28.md; criterion 2 says both pass.

Characterisation tests: none are planned. Any test that passes before the green is declared here before the red is committed (TWA line 88).

Merge and gate (D296): main merged into card-463, the gate on its tip under the heavy lock (the CLI built first, then dotnet test Avowry.sln --filter "Status!=Pending", plus this card's tests and the full Python suite), then a fast-forward. No push.

## Amendment 1 (2026-11-28T08:58:28Z from date -u; after the QA review, before any new test)

The QA review (review.md, SIGN-OFF) found revert rows that pass every test in code the criteria depend on, and asked for tests in this card for four of them. These tests are declared here, before they are written, as boundary tests on behaviour that is already correct: they will pass on arrival, so each is proven instead by the revert it must catch (TEAM_WORKING_AGREEMENT.md line 88: declared up front with the reason; mutation evidence recorded):
- the #id shape: a bare "#" and bare digits are refused (reverts I2 and I3);
- the three-word minimum on the passing side: a reason of exactly three words passes (reverts N4 and N5);
- the date source: a Date: line wins over a disagreeing file name, and each source works alone (reverts D4, D5 and D6);
- every failing file and line is reported: two failing files with three findings (reverts A5 and X5).
The test author writes them, runs each listed revert on a scratch copy to show it now fails a test, and records the table. The other "passed all" rows (the colon after none, the section end, a #id mentioned in prose, silent skips and tracebacks) go to follow-up cards at the retro.
