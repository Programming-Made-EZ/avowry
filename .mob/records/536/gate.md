# Card 536 gate (D296; written 2026-11-29T20:47:47Z from date -u)

On card-536 at 862b4ea (main merged in, no code change from main), under heavy-avowry.lock; the CLI built before the tests (D296); loop_checklists in the gate (D310 (a)); the retro-pushed comparison (D312 (c)). The account's home folder is written as ~.

Result: GREEN. Compiler 344/344, acceptance 1583/1583, card and board tests (test_mob_process_536, test_mob_process, test_mob_process_repeat_evidence) 123 OK, the full Python suite 1203 tests with only the same 15 older failures as card 467's gate (card #447; names compared one for one), loop_checklists the 5-problem decider.md baseline, every other check rc 0.

Two corrections to the log below, by the facilitator:

- The log's 'Ran 1170 tests in 1179.736s' and its FAIL list were printed from card 467's old output file: the gate script was made from card 467's with sed, which replaced only the first 'py467' on that line, so the suite wrote py536.txt and the summary read py467.txt. The real run (py536.txt): 'Ran 1203 tests in 2209.782s', 'FAILED (failures=15, skipped=8)', and the same 15 failure names as card 467's, compared with diff.
- 'retro-pushed exit 0 ... MISMATCH' is the comparison script's stale expectation (written under the push hold, it expects every retro since 2026-11-27 to be unpushed); with the hold lifted (D315) the check reports none unreachable, and git cat-file on origin/main (17ce264) finds all six retros of 2026-11-27 to 2026-11-29. Correct now; the comparison is to be rewritten to expect what origin lacks.

After the gate main had records-only commits (the D323 proposal and its records), so main was merged into card-536 a second time (b1281ef). git diff --name-only 862b4ea b1281ef lists only .mob/records files and MOB.md (0 others); on b1281ef no-holdout, retro-followups, retro-pick, rerank-note, process-wiki and decisions-index all pass (41 s). main was fast-forwarded to b1281ef.

```
lock check 2026-11-29T19:25:00Z:
seen: no other heavy-*.lock file
free
acquire 2026-11-29T19:25:00Z:
seen: no other heavy-*.lock file
acquired: pid=751362 winpid=13272
HEAD 862b4ea54e866a7465faddfc05e0284df63a50a8 start 2026-11-29T19:25:00Z
Build succeeded.
cli build rc=0 2026-11-29T19:25:13Z
Passed!  - Failed:     0, Passed:   344, Skipped:     0, Total:   344, Duration: 1 s - Avowry.Compiler.Tests.dll (net8.0)
Passed!  - Failed:     0, Passed:  1583, Skipped:     0, Total:  1583, Duration: 21 m 43 s - Avowry.Acceptance.Tests.dll (net8.0)
dotnet test rc=0 end 2026-11-29T19:47:17Z
Ran 123 tests in 1260.088s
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
python suite rc=1 end 2026-11-29T20:45:09Z
decider.md: item 'The record is appended to its area file under docs/decisions/, gets one entry in docs/decisions/areas.json, and the index is rebuilt (`python scripts/build-decisions-index.py`, checked by `python scripts/check-decisions-index.py`, which the pre-commit hook runs). Gate: `scripts/check-decisions-index.py`.' names `scripts/check-decisions-index.py`, which is not a gate script (a .py mob tool at this repository's top level or under hooks/, or a hook under templates/hooks/)
decider.md: the ruling item 'voters are the declared roles' lost what the template gives it: mob_process.py record, its evidence ('the decider record'; a mob may add to it, never swap it)
decider.md: the ruling item '<role> (<model>): vote' lost what the template gives it: mob_process.py record, its evidence ('the ballots in the decider record'; a mob may add to it, never swap it)
decider.md: the ruling item 'probe evidence' lost what the template gives it: mob_process.py record
decider.md: the ruling item 'tally groups by role' is missing as an item of its own (a mob may add items, never drop one or fold it into another ruling item); it carries: mob_process.py record, #23
loop_checklists rc=1 (baseline: exit 1 with the 5 older decider.md problems)
no-holdout rc=0
retro-followups rc=0
retro-pick rc=0
retro-pushed exit 0
expected not reachable: card-201-2026-11-27.md, card-462-2026-11-28.md, card-463-2026-11-28.md, card-464-2026-11-28.md, card-466-2026-11-28.md, card-467-2026-11-28.md
reported not reachable: 
other lines: 0
MISMATCH
retro-pushed comparison done (D312 (c))
.mob/records/rerank/2026-11-29-d317-d318.md: committed in or after docs/retros/experiments.md
rerank-note rc=0
process-wiki: OK (19 pages)
process-wiki rc=0
release 2026-11-29T20:45:52Z:
released
```
