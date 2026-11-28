# Card 462 gate (D296; written 2026-11-28T03:29:44Z from date -u)

On card-462 at 665c27b (main merged in first), under heavy-avowry.lock; the CLI is built before the tests (D296):

```
lock check 2026-11-28T02:52:29Z:
seen: no other heavy-*.lock file
free
acquire 2026-11-28T02:52:29Z:
seen: no other heavy-*.lock file
acquired: pid=671084 winpid=36084
HEAD 665c27b1bb438762824f8a26e0e7ba8bb4ed4352 start 2026-11-28T02:52:29Z
Build succeeded.
cli build rc=0 2026-11-28T02:52:41Z
Passed!  - Failed:     0, Passed:   344, Skipped:     0, Total:   344, Duration: 1 s - Avowry.Compiler.Tests.dll (net8.0)
Passed!  - Failed:     0, Passed:  1583, Skipped:     0, Total:  1583, Duration: 19 m 53 s - Avowry.Acceptance.Tests.dll (net8.0)
dotnet test rc=0 end 2026-11-28T03:12:52Z
Ran 21 tests in 0.080s
OK
board tests rc=0
Ran 1071 tests in 978.655s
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
python suite rc=1 end 2026-11-28T03:29:13Z
no-holdout rc=0
release 2026-11-28T03:29:14Z:
released
```

Result: GREEN. dotnet: compiler 344 of 344, acceptance 1583 of 1583; the board tests (test_rerank_462, test_board_newcard) 21 OK; check-no-holdout-in-tracked-files.py exit 0. The full Python suite (1071 tests) has 15 failures, by name the older ones of card #447 (.mob/records/462/live-docs-baseline.md and .mob/records/201/gate.md); none comes from card 462.
