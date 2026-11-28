# Card 463 gate (D296; written 2026-11-28T09:55:22Z from date -u)

On card-463 at 7d82a68 (main merged in first), under heavy-avowry.lock; the CLI built before the tests (D296):

```
lock check 2026-11-28T09:14:45Z:
seen: no other heavy-*.lock file
free
acquire 2026-11-28T09:14:45Z:
seen: no other heavy-*.lock file
acquired: pid=681099 winpid=50316
HEAD 7d82a68c40e91394fcc8947febdfed5944d38502 start 2026-11-28T09:14:45Z
Build succeeded.
cli build rc=0 2026-11-28T09:14:56Z
Passed!  - Failed:     0, Passed:   344, Skipped:     0, Total:   344, Duration: 1 s - Avowry.Compiler.Tests.dll (net8.0)
Passed!  - Failed:     0, Passed:  1583, Skipped:     0, Total:  1583, Duration: 21 m 12 s - Avowry.Acceptance.Tests.dll (net8.0)
dotnet test rc=0 end 2026-11-28T09:36:27Z
Ran 104 tests in 106.670s
OK
board tests rc=0
Ran 1089 tests in 1010.429s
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
python suite rc=1 end 2026-11-28T09:55:06Z
no-holdout rc=0
retro-followups rc=0
release 2026-11-28T09:55:07Z:
released
```

Result: GREEN. dotnet: compiler 344 of 344, acceptance 1583 of 1583; the card's tests with test_mob_process 104 OK; check-no-holdout-in-tracked-files.py exit 0; check-retro-followups.py exit 0 on the real retros. The full Python suite (1089 tests) has 15 failures, by name the older ones of card #447 (.mob/records/462/live-docs-baseline.md); none comes from card 463.
