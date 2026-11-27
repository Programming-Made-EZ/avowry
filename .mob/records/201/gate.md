# Card 201 gate (heavy run; written 2026-11-27T11:35:50Z from date -u)

Command: `dotnet test Avowry.sln --filter "Status!=Pending"` in ~/projects/wt-201 (card-201 at 3296d7f), run by the facilitator's gate201.sh: lock check of other mobs' heavy-*.lock files by PID, heavy-avowry.lock taken, the test run, the lock released.

## Try 1 (not a gate result)
The facilitator named the wrong solution file (Phrase.sln; this tree's is Avowry.sln), so dotnet exited in one second with rc=1 and no test ran. Its log:
```
lock check 2026-11-27T11:15:24Z:
seen: no other heavy-*.lock file
free
acquire 2026-11-27T11:15:24Z:
seen: no other heavy-*.lock file
acquired: pid=645093 winpid=40636
HEAD 3296d7fb3c352a9b485b7e5072b6ed7376f76b1d start 2026-11-27T11:15:24Z
rc=1 end 2026-11-27T11:15:25Z
release 2026-11-27T11:15:25Z:
released
```

## Try 2: the gate result
```
lock check 2026-11-27T11:15:42Z:
seen: no other heavy-*.lock file
free
acquire 2026-11-27T11:15:42Z:
seen: no other heavy-*.lock file
acquired: pid=645122 winpid=43864
HEAD 3296d7fb3c352a9b485b7e5072b6ed7376f76b1d start 2026-11-27T11:15:42Z
Passed!  - Failed:     0, Passed:   344, Skipped:     0, Total:   344, Duration: 2 s - Avowry.Compiler.Tests.dll (net8.0)
Passed!  - Failed:     0, Passed:  1583, Skipped:     0, Total:  1583, Duration: 19 m 23 s - Avowry.Acceptance.Tests.dll (net8.0)
rc=0 end 2026-11-27T11:35:28Z
release 2026-11-27T11:35:28Z:
released
```

Result: GREEN. Avowry.Compiler.Tests 344 of 344, Avowry.Acceptance.Tests 1583 of 1583, 0 failed, 0 skipped; rc=0. The lock was held 11:15:42Z to 11:35:28Z by WINPID 43864; no other mob's heavy lock was seen.

## Merged-main gate (coach FAIL AC-020, option b; written 2026-11-27T14:17:11Z from date -u)

**Why the merge was not a fast-forward:** main had 28 record and process commits (D287 to D290, coach-finding records, AC-007) that card-201 did not have. The facilitator merged card-201 into main with --no-ff (81f888c) instead of first merging main into card-201, gating that tip and fast-forwarding main, which is what TEAM_WORKING_AGREEMENT.md lines 52-53 ask for. Option (b) keeps 81f888c and gates main itself. From now on: merge main into the card branch, gate the card tip, then fast-forward main.

### Run 1 on 81f888c (11:40:39Z to 12:23:20Z)
Compiler 344/344; acceptance 132 failed of 1583; Python suite 17 failures; mob_process 3 errors. **Root cause of the 132:** the main checkout's built CLI was older than its sources, so every CLI test stopped at PhraseCli.EnsureFresh ("Avowry CLI is stale, run dotnet build src/Avowry.Cli"; one test re-run under the lock, 12:23:42Z to 12:23:46Z). **Two of the mob_process errors** were the facilitator's own: cycle-start.md (D287) did not start with its INDEX summary. Fixed in f167c3a.

### Run 2 on f167c3a (CLI rebuilt first; 12:37:24Z to 13:21:49Z)
Compiler 344/344, acceptance 1583/1583. The Python suite had 15 failures; one came from card 201: test_live_docs_266 flagged bench/README.md:29 (the old language name). Fixed by the seat ctx-201x1 in 13c39c5.

### Run 3 on 13c39c5: the result
```
lock check 2026-11-27T13:35:22Z:
seen: no other heavy-*.lock file
free
acquire 2026-11-27T13:35:22Z:
seen: no other heavy-*.lock file
acquired: pid=648150 winpid=14012
Build succeeded.
cli build rc=0
HEAD 13c39c56a23b38e72b3b43bcf84302e8af14ab36 start 2026-11-27T13:35:26Z
Passed!  - Failed:     0, Passed:   344, Skipped:     0, Total:   344, Duration: 1 s - Avowry.Compiler.Tests.dll (net8.0)
Passed!  - Failed:     0, Passed:  1583, Skipped:     0, Total:  1583, Duration: 16 m 50 s - Avowry.Acceptance.Tests.dll (net8.0)
rc=0 end 2026-11-27T13:52:28Z
python suite start 2026-11-27T13:52:28Z
Ran 1056 tests in 734.797s
FAILED (failures=15, skipped=8)
FAIL: test_t01_every_hit_line_is_a_pinned_exception_and_there_are_exactly_nine (test_live_docs_266.GuardScan266.test_t01_every_hit_line_is_a_pinned_exception_and_there_are_exactly_nine)
FAIL: test_t02_each_exception_is_found_once_and_holds_no_old_name_once_its_token_is_masked (test_live_docs_266.GuardScan266.test_t02_each_exception_is_found_once_and_holds_no_old_name_once_its_token_is_masked)
FAIL: test_t10_putting_phrase_back_in_readme_line_3_fails_the_scan (test_live_docs_266.GuardScan266.test_t10_putting_phrase_back_in_readme_line_3_fails_the_scan)
FAIL: test_t11_putting_phrase_back_in_the_agreement_line_156_fails_the_scan (test_live_docs_266.GuardScan266.test_t11_putting_phrase_back_in_the_agreement_line_156_fails_the_scan)
FAIL: test_t12_putting_phrase_back_in_the_crlf_line_23_of_experiment_e1_fails_the_scan (test_live_docs_266.GuardScan266.test_t12_putting_phrase_back_in_the_crlf_line_23_of_experiment_e1_fails_the_scan)
FAIL: test_t14_the_scan_is_not_vacuous (test_live_docs_266.GuardScan266.test_t14_the_scan_is_not_vacuous)
FAIL: test_eol_unchanged (test_rename_196.ListsAndStrings.test_eol_unchanged) (project='Avowry.Compiler.Tests')
FAIL: test_eol_unchanged (test_rename_196.ListsAndStrings.test_eol_unchanged) (project='Avowry.Acceptance.Tests')
FAIL: test_lists_equal (test_rename_196.ListsAndStrings.test_lists_equal) (project='Avowry.Compiler.Tests')
FAIL: test_lists_equal (test_rename_196.ListsAndStrings.test_lists_equal) (project='Avowry.Acceptance.Tests')
FAIL: test_new_dirs_tracked_old_gone (test_rename_196.RenameCycle1.test_new_dirs_tracked_old_gone)
FAIL: test_launcher_scan_not_vacuous (test_rename_197.ListsAndPaths.test_launcher_scan_not_vacuous)
FAIL: test_lists_equal_baseline (test_rename_197.ListsAndPaths.test_lists_equal_baseline) (project='Avowry.Compiler.Tests')
FAIL: test_lists_equal_baseline (test_rename_197.ListsAndPaths.test_lists_equal_baseline) (project='Avowry.Acceptance.Tests')
FAIL: test_commands_name_tracked_solution (test_rename_197.OldCommandRefused.test_commands_name_tracked_solution)
unittest rc=1
::error::mob-process: MOB.md is 41 non-MOB commits stale (maximum 3)
mob_process rc=1
no-holdout rc=0 end 2026-11-27T14:16:45Z
release 2026-11-27T14:16:45Z:
released
```

**Result.** dotnet is GREEN (344/344, 1583/1583), and check-no-holdout-in-tracked-files.py exits 0. The 15 Python failures predate card 201. Evidence: the same 15 fail on card-201 at 3296d7f, which has no main-only commits. A copy of the branch point cb8a85e, extracted to a temporary folder and re-initialised as a fresh repository (so ignored files and history differ), fails test_rename_196 and 197 (9 failures and 3 errors) and test_live_docs_266. Its messages name only HANDOFF.md:32 and :40, the stale HANDOFF pins, and the missing "Card 266 green 1" commit, never a card 201 file. After 13c39c5, no failure message names a card 201 file. mob_process fails only on MOB.md being stale; MOB.md is regenerated in the records step after Done. The pre-existing failures are follow-ups for retro cards (follow-ups.md).
