# Card 466 gate (D296; written 2026-11-28T12:47:43Z from date -u)

On card-466 at 43ba855 (main merged in first), under heavy-avowry.lock; the CLI built before the tests (D296):

```
lock check 2026-11-28T12:05:57Z:
seen: no other heavy-*.lock file
free
acquire 2026-11-28T12:05:57Z:
seen: no other heavy-*.lock file
acquired: pid=686722 winpid=32224
HEAD 43ba855a0960cbb0c0b95a6aa5efc6e11b10c8fd start 2026-11-28T12:05:57Z
Build succeeded.
cli build rc=0 2026-11-28T12:06:09Z
Passed!  - Failed:     0, Passed:   344, Skipped:     0, Total:   344, Duration: 2 s - Avowry.Compiler.Tests.dll (net8.0)
Passed!  - Failed:     0, Passed:  1583, Skipped:     0, Total:  1583, Duration: 21 m 45 s - Avowry.Acceptance.Tests.dll (net8.0)
dotnet test rc=0 end 2026-11-28T12:28:15Z
Ran 126 tests in 110.353s
OK
board tests rc=0
Ran 1111 tests in 1031.767s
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
python suite rc=1 end 2026-11-28T12:47:19Z
no-holdout rc=0
retro-followups rc=0
retro-pick rc=0
retro-pick rc=0
release 2026-11-28T12:47:21Z:
released
```

Result: GREEN. The full Python suite's 15 failures are the same list, by name, as card 463's gate (the older failures of card #447: test_live_docs_266 and test_rename_196/197); no new failure. retro-pick printed twice because the gate script carried the check twice (a facilitator edit applied twice); both runs exit 0.

Next: the fast-forward of main to this commit, then the retro voices, started by the facilitator after the coach's verdict (D308, AC-099).

Correction (written 2026-11-28T12:50:01Z from date -u; coach WARN AC-116): the Next line above was wrong. Under D296 the fast-forward of main is part of the gate step (merge main into the card branch, gate the tip, then fast-forward), as on card 463, so main was fast-forwarded to this commit at 12:48:01Z with the gate record, before the coach's verdict, by design. The step that waits for the verdict is the retro. Next: the retro voices, started by the facilitator after the coach's verdict on this correction (D308, AC-099).
