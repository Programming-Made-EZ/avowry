# Card 464 gate (D296; written 2026-11-28T16:18:21Z from date -u)

On card-464 at 73b9c71 (main merged in first), under heavy-avowry.lock; the CLI built before the tests (D296); loop_checklists in the gate (D310 (a)). The account's home folder in the log is written as ~.

```
lock check 2026-11-28T15:38:03Z:
seen: no other heavy-*.lock file
free
acquire 2026-11-28T15:38:04Z:
seen: no other heavy-*.lock file
acquired: pid=696761 winpid=33552
HEAD 73b9c7188795cb5832555c7864d6708ac984f559 start 2026-11-28T15:38:04Z
Build succeeded.
cli build rc=0 2026-11-28T15:38:16Z
Passed!  - Failed:     0, Passed:   344, Skipped:     0, Total:   344, Duration: 1 s - Avowry.Compiler.Tests.dll (net8.0)
Passed!  - Failed:     0, Passed:  1583, Skipped:     0, Total:  1583, Duration: 20 m 41 s - Avowry.Acceptance.Tests.dll (net8.0)
dotnet test rc=0 end 2026-11-28T15:59:17Z
Ran 147 tests in 136.706s
OK
board tests rc=0
Ran 1132 tests in 971.261s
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
python suite rc=1 end 2026-11-28T16:17:47Z
decider.md: item 'The record is appended to its area file under docs/decisions/, gets one entry in docs/decisions/areas.json, and the index is rebuilt (`python scripts/build-decisions-index.py`, checked by `python scripts/check-decisions-index.py`, which the pre-commit hook runs). Gate: `scripts/check-decisions-index.py`.' names `scripts/check-decisions-index.py`, which is not a gate script (a .py mob tool at this repository's top level or under hooks/, or a hook under templates/hooks/)
decider.md: the ruling item 'voters are the declared roles' lost what the template gives it: mob_process.py record, its evidence ('the decider record'; a mob may add to it, never swap it)
decider.md: the ruling item '<role> (<model>): vote' lost what the template gives it: mob_process.py record, its evidence ('the ballots in the decider record'; a mob may add to it, never swap it)
decider.md: the ruling item 'probe evidence' lost what the template gives it: mob_process.py record
decider.md: the ruling item 'tally groups by role' is missing as an item of its own (a mob may add items, never drop one or fold it into another ruling item); it carries: mob_process.py record, #23
loop_checklists rc=1 (baseline: exit 1 with the 5 older decider.md problems)
no-holdout rc=0
retro-followups rc=0
retro-pick rc=0
~\projects\wt-464\docs\retros\card-201-2026-11-27.md:ca6b7eb4dcadc2c3a7e1f367d74f348b7db975a4: not reachable from origin/main
~\projects\wt-464\docs\retros\card-462-2026-11-28.md:f8a3289c502c1d6f0389991933793a162aa51e9a: not reachable from origin/main
~\projects\wt-464\docs\retros\card-463-2026-11-28.md:f8a3289c502c1d6f0389991933793a162aa51e9a: not reachable from origin/main
~\projects\wt-464\docs\retros\card-466-2026-11-28.md:34d8a297420256fc4caeb5e1eb0e79f136443fe2: not reachable from origin/main
retro-pushed rc=1 (expected 1 under the push hold: the real retros are not on origin/main)
release 2026-11-28T16:17:50Z:
released
```

Result: GREEN. The full Python suite's 15 failures are the same list, by name, as card 466's gate (the older failures of card #447); no new failure. loop_checklists shows exactly the 5 older decider.md problems, the baseline, and nothing new. check-retro-pushed.py exits 1 as the card expects under the push hold: the four real retros dated 2026-11-27 or later are not reachable from origin/main (2cd98f4). In no-argument mode it names each retro by its absolute path, which holds the account's home folder; that is raised at the retro.

Under D296 the fast-forward of main to this commit is part of this gate step, as on cards 463 and 466.

Next: the retro voices, started by the facilitator after the coach's verdict on this gate (D302, D308, AC-099).
