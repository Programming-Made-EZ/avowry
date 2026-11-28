# Card 467 gate (D296; written 2026-11-28T21:15:54Z from date -u)

On card-467 at ed10c1f (main merged in a second time, after records-only commits on main), under heavy-avowry.lock; the CLI built before the tests (D296); loop_checklists in the gate (D310 (a)); retro-pushed's lines compared with the expected list (D312 (c)). The account's home folder in the log is written as ~.

```
lock check 2026-11-28T20:27:20Z:
seen: no other heavy-*.lock file
free
acquire 2026-11-28T20:27:20Z:
seen: no other heavy-*.lock file
acquired: pid=706165 winpid=51064
HEAD ed10c1f8bd0b1612be5794e012b33c277f701619 start 2026-11-28T20:27:21Z
Build succeeded.
cli build rc=0 2026-11-28T20:27:34Z
Passed!  - Failed:     0, Passed:   344, Skipped:     0, Total:   344, Duration: 1 s - Avowry.Compiler.Tests.dll (net8.0)
Passed!  - Failed:     0, Passed:  1583, Skipped:     0, Total:  1583, Duration: 23 m 35 s - Avowry.Acceptance.Tests.dll (net8.0)
dotnet test rc=0 end 2026-11-28T20:51:31Z
Ran 185 tests in 213.011s
OK
board tests rc=0
Ran 1170 tests in 1179.736s
FAILED (failures=15, skipped=8)
FAIL: test_commands_name_tracked_solution
FAIL: test_eol_unchanged
FAIL: test_eol_unchanged
FAIL: test_launcher_scan_not_vacuous
FAIL: test_lists_equal
FAIL: test_lists_equal
FAIL: test_lists_equal_baseline
FAIL: test_lists_equal_baseline
FAIL: test_new_dirs_tracked_old_gone
FAIL: test_t01_every_hit_line_is_a_pinned_exception_and_there_are_exactly_nine
FAIL: test_t02_each_exception_is_found_once_and_holds_no_old_name_once_its_token_is_masked
FAIL: test_t10_putting_phrase_back_in_readme_line_3_fails_the_scan
FAIL: test_t11_putting_phrase_back_in_the_agreement_line_156_fails_the_scan
FAIL: test_t12_putting_phrase_back_in_the_crlf_line_23_of_experiment_e1_fails_the_scan
FAIL: test_t14_the_scan_is_not_vacuous
python suite rc=1 end 2026-11-28T21:14:46Z
decider.md: item 'The record is appended to its area file under docs/decisions/, gets one entry in docs/decisions/areas.json, and the index is rebuilt (`python scripts/build-decisions-index.py`, checked by `python scripts/check-decisions-index.py`, which the pre-commit hook runs). Gate: `scripts/check-decisions-index.py`.' names `scripts/check-decisions-index.py`, which is not a gate script (a .py mob tool at this repository's top level or under hooks/, or a hook under templates/hooks/)
decider.md: the ruling item 'voters are the declared roles' lost what the template gives it: mob_process.py record, its evidence ('the decider record'; a mob may add to it, never swap it)
decider.md: the ruling item '<role> (<model>): vote' lost what the template gives it: mob_process.py record, its evidence ('the ballots in the decider record'; a mob may add to it, never swap it)
decider.md: the ruling item 'probe evidence' lost what the template gives it: mob_process.py record
decider.md: the ruling item 'tally groups by role' is missing as an item of its own (a mob may add items, never drop one or fold it into another ruling item); it carries: mob_process.py record, #23
loop_checklists rc=1 (baseline: exit 1 with the 5 older decider.md problems)
no-holdout rc=0
retro-followups rc=0
retro-pick rc=0
retro-pushed exit 1
expected not reachable: card-201-2026-11-27.md, card-462-2026-11-28.md, card-463-2026-11-28.md, card-464-2026-11-28.md, card-466-2026-11-28.md
reported not reachable: card-201-2026-11-27.md, card-462-2026-11-28.md, card-463-2026-11-28.md, card-464-2026-11-28.md, card-466-2026-11-28.md
other lines: 0
MATCH
retro-pushed comparison done (D312 (c))
.mob/records/rerank/2026-11-28-card-464-retro.md: committed in or after docs/retros/card-464-2026-11-28.md
rerank-note rc=0
process-wiki: OK (19 pages)
process-wiki rc=0
release 2026-11-28T21:15:29Z:
released
```

Result: GREEN. The full Python suite's 15 failures are the same list, by name, as cards 464 and 466 (the older failures of card #447); no new failure. loop_checklists shows exactly the 5 older decider.md problems. The D312 (c) comparison is a MATCH: check-retro-pushed.py reports exactly the five retros dated 2026-11-27 or later as not reachable from origin/main (2cd98f4) under the push hold. The card's own check, check-rerank-note.py, exits 0 on the real repository (card 464's note is committed with its retro). process-wiki OK.

Under D296 the fast-forward of main to this commit is part of this gate step, as on cards 463, 466 and 464.

Next: the retro voices, started by the facilitator after the coach's verdict on this gate (D302, D308, AC-099).
