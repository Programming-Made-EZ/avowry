# Card 551 test runs before and after the fix (coach FAIL AC-332; run by the facilitator 2026-11-30T15:05:27Z from date -u)

tests/test_mob_process_551.py (from 2af2153) on the code before the fix (367aaf3, extracted with git archive into a new scratch folder):
```
test_criterion_1_open_card_retro_not_over_limit (tests.test_mob_process_551.MobProcess551.test_criterion_1_open_card_retro_not_over_limit) ... ERROR
test_criterion_2_limit_is_highest_board_plus_fifty (tests.test_mob_process_551.MobProcess551.test_criterion_2_limit_is_highest_board_plus_fifty) ... E
test_criterion_3_empty_board_uses_closed_only (tests.test_mob_process_551.MobProcess551.test_criterion_3_empty_board_uses_closed_only) ... ERROR
ERROR: test_criterion_1_open_card_retro_not_over_limit (tests.test_mob_process_551.MobProcess551.test_criterion_1_open_card_retro_not_over_limit)
ERROR: test_criterion_2_limit_is_highest_board_plus_fifty (tests.test_mob_process_551.MobProcess551.test_criterion_2_limit_is_highest_board_plus_fifty
ERROR: test_criterion_3_empty_board_uses_closed_only (tests.test_mob_process_551.MobProcess551.test_criterion_3_empty_board_uses_closed_only)
Ran 3 tests in 0.056s
FAILED (errors=3)
```

All three ERROR with AttributeError: module 'mob_process' has no attribute 'retro_cards_audit_maximum': the tests call the new helper, so they cannot show criteria 1 and 2 failing and criterion 3 passing on today's code. A behavioural red through the public check is asked of a test-author seat (prompt-551-red2.md).

On main (2af2153 and after):
```
test_criterion_1_open_card_retro_not_over_limit (tests.test_mob_process_551.MobProcess551.test_criterion_1_open_card_retro_not_over_limit) ... ok
test_criterion_2_limit_is_highest_board_plus_fifty (tests.test_mob_process_551.MobProcess551.test_criterion_2_limit_is_highest_board_plus_fifty) ... o
test_criterion_3_empty_board_uses_closed_only (tests.test_mob_process_551.MobProcess551.test_criterion_3_empty_board_uses_closed_only) ... ok
Ran 3 tests in 0.088s
OK
```
