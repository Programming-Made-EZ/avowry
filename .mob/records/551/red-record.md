# Card 551 red record

## Behavioural red (ctx-551r2)

Test author: grok grok-4.6, context ctx-551r2.
Commit: `3307ae1dd5d465adde549d67fc694e835e31089d` (hooks ran; `tests/test_mob_process_551_behaviour.py` only).
Times from `date -u`.

The tests drive `run_check` and assert on its output lines. They do not call `retro_cards_audit_maximum`.

### On 367aaf3 (code before the fix)

Extract: `git archive 367aaf3 scripts tests .mob/records/LEGACY.json` into a new scratch folder under the temp directory (`~/AppData/Local/Temp/avowry-551-behavioural-red-20261130T071809`), then the new test file copied in. Folder kept.

Time: `Mon Nov 30 15:18:18 UTC 2026`

```
test_criterion_1_open_card_retro_not_over_limit (tests.test_mob_process_551_behaviour.MobProcess551Behaviour.test_criterion_1_open_card_retro_not_over_limit) ... FAIL
test_criterion_2_limit_is_highest_board_plus_fifty (tests.test_mob_process_551_behaviour.MobProcess551Behaviour.test_criterion_2_limit_is_highest_board_plus_fifty) ... FAIL
test_criterion_3_empty_board_uses_closed_only (tests.test_mob_process_551_behaviour.MobProcess551Behaviour.test_criterion_3_empty_board_uses_closed_only) ... ok
Ran 3 tests in 0.090s
FAILED (failures=2)
```

Criterion 1 FAIL: `AssertionError: Lists differ: [] != ['Cards number 536 exceeds the audit maximum 517']`

Criterion 2 FAIL: `AssertionError: True is not false : ['Cards number 599 exceeds the audit maximum 517', 'Cards number 598 exceeds the audit maximum 517']`

Criterion 3 PASS.

### On main (after the fix)

Time: `Mon Nov 30 15:18:18 UTC 2026`

```
test_criterion_1_open_card_retro_not_over_limit (tests.test_mob_process_551_behaviour.MobProcess551Behaviour.test_criterion_1_open_card_retro_not_over_limit) ... ok
test_criterion_2_limit_is_highest_board_plus_fifty (tests.test_mob_process_551_behaviour.MobProcess551Behaviour.test_criterion_2_limit_is_highest_board_plus_fifty) ... ok
test_criterion_3_empty_board_uses_closed_only (tests.test_mob_process_551_behaviour.MobProcess551Behaviour.test_criterion_3_empty_board_uses_closed_only) ... ok
Ran 3 tests in 0.115s
OK
```

All three pass.
