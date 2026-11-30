SIGN-OFF

<!-- Card 551 acceptance sign-off: agy gemini-3.8-flash-medium, ctx-551pm, read-only, 231 s, picked by the D322 picker (prompt .mob/records/551/prompt-551-pm.md); the reply as printed -->

<!-- agy gemini-3.8-flash-medium, ctx-551pm -->

### Criterion-to-Test Table

| Criterion | Test | Evidence |
|---|---|---|
| 1. **Scenario: [O] an open card's retro passes**: Given closed issues up to 467, `board/536-some-card.md`, and a retro whose Cards line is 536, `scripts/mob_process.py check` prints no "exceeds the audit maximum" line for that retro. | `tests.test_mob_process_551_behaviour.MobProcess551Behaviour.test_criterion_1_open_card_retro_not_over_limit` (backed also by unit test `tests.test_mob_process_551.MobProcess551.test_criterion_1_open_card_retro_not_over_limit`) | Fails on code before the fix (`367aaf3`) with `AssertionError: Lists differ: [] != ['Cards number 536 exceeds the audit maximum 517']` because the limit was `467 + 50 = 517`. Passes on main (`3307ae1` / `2af2153`) where the limit is `max(467, 536) + 50 = 586`, allowing retro 536 through without error. |
| 2. **Scenario: [B] the limit is the highest card on the board or closed, plus 50**: Given closed issues up to 467 and highest board file 548, retros naming 598 and 599 result in 598 passing and 599 refused with exact message `"Cards number 599 exceeds the audit maximum 598"`. | `tests.test_mob_process_551_behaviour.MobProcess551Behaviour.test_criterion_2_limit_is_highest_board_plus_fifty` (backed also by unit test `tests.test_mob_process_551.MobProcess551.test_criterion_2_limit_is_highest_board_plus_fifty`) | Fails on code before the fix (`367aaf3`) with `AssertionError: True is not false : ['Cards number 599 exceeds the audit maximum 517', 'Cards number 598 exceeds the audit maximum 517']` because the limit was 517. Passes on main (`3307ae1` / `2af2153`) where `max(467, 548) + 50 = 598`, so 598 passes and 599 fails with `"Cards number 599 exceeds the audit maximum 598"`. |
| 3. **Scenario: [E] no board files**: Given an empty board folder, the limit remains the highest closed issue plus 50 as before, with output otherwise unchanged. | `tests.test_mob_process_551_behaviour.MobProcess551Behaviour.test_criterion_3_empty_board_uses_closed_only` (backed also by unit test `tests.test_mob_process_551.MobProcess551.test_criterion_3_empty_board_uses_closed_only`) | Passes on code before the fix (`367aaf3`), confirming baseline behaviour with closed max 467 yielding limit 517. Passes on main (`3307ae1` / `2af2153`), confirming unchanged baseline behaviour when `board/` has no card files (`board_card_maximum` defaults to 0, giving limit `467 + 50 = 517`). |

### Limits Accepted

- Non-numeric filenames under `board/` (such as `usable-v1-ratchet.json` or markdown files without leading digits) are not card files and are ignored.
- A missing `board/` folder is handled safely without error and behaves identically to an empty board folder (maximum 0).
- Only markdown files matching `^(\d+)-` directly in `board/` are counted.
- Cards numbered beyond `max(closed, board) + 50` remain rejected, preserving the audit check's ability to catch mistyped card numbers in retros.

### What Could Not Be Checked

- The push that the defect had blocked passes again (`push-log.jsonl` shows rc 0 since `957e68a`; `push-log.jsonl` is not stored in the repository and cannot be read locally).
- Remote git push hooks, live GitHub API calls (`gh issue list`), and Discussion counter gaps against remote GitHub state (checked read-only and offline via repository records and mock-driven tests per sandbox rules).
