# test_live_docs_266 baseline for card 462 (coach FAIL AC-066; written 2026-11-28T02:31:19Z from date -u)

Run at 2026-11-28T02:30:58Z (from date -u, after both runs) on main at ac734cd (the checkout's branch point for card-462 is 5ee00ba; main holds only records commits since) and on card-462 at 155e8bb, each with `python -m unittest discover -s tests -p test_live_docs_266.py`:

```
== main
FAIL: test_t01_every_hit_line_is_a_pinned_exception_and_there_are_exactly_nine
FAIL: test_t02_each_exception_is_found_once_and_holds_no_old_name_once_its_token_is_masked
FAIL: test_t10_putting_phrase_back_in_readme_line_3_fails_the_scan
FAIL: test_t11_putting_phrase_back_in_the_agreement_line_156_fails_the_scan
FAIL: test_t12_putting_phrase_back_in_the_crlf_line_23_of_experiment_e1_fails_the_scan
FAIL: test_t14_the_scan_is_not_vacuous
Ran 17 tests in 35.786s
FAILED (failures=6)
== card-462
FAIL: test_t01_every_hit_line_is_a_pinned_exception_and_there_are_exactly_nine
FAIL: test_t02_each_exception_is_found_once_and_holds_no_old_name_once_its_token_is_masked
FAIL: test_t10_putting_phrase_back_in_readme_line_3_fails_the_scan
FAIL: test_t11_putting_phrase_back_in_the_agreement_line_156_fails_the_scan
FAIL: test_t12_putting_phrase_back_in_the_crlf_line_23_of_experiment_e1_fails_the_scan
FAIL: test_t14_the_scan_is_not_vacuous
Ran 17 tests in 35.792s
FAILED (failures=6)
```

The failing tests are the same six by name on both trees (diff empty). The same six are listed as older failures in .mob/records/201/gate.md (the merged-main gate of 2026-11-27) and are card #447's subject; card 462 changes no file the scan reads.
