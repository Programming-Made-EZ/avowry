# Card 166 ESUC RED (owner ruling 2026-11-30 20:32 PT)

Command: `python -m unittest tests.board.test_story_persona.DimensionsOfDifficultyTests tests.board.test_board_newcard.NewCardTests.test_a_draft_missing_a_dimensions_answer_is_refused tests.board.test_board_newcard.NewCardTests.test_a_draft_with_a_yes_and_no_fix_is_refused -v`

Parent: 70718e0. Four failures, existing persona and new_card tests still pass.

- `test_a_card_missing_a_dimensions_answer_is_refused`: AssertionError: unexpectedly None (`check_card` accepts a Ready story with Communication unanswered)
- `test_a_yes_with_no_fix_is_refused`: AssertionError: unexpectedly None (`check_card` accepts Environment: yes with no mitigation)
- `test_a_draft_missing_a_dimensions_answer_is_refused`: AssertionError: ValueError not raised (`new_card.check_draft` accepts a draft with no Dimensions lines)
- `test_a_draft_with_a_yes_and_no_fix_is_refused`: AssertionError: ValueError not raised (`new_card.check_draft` accepts Environment: yes with no mitigation)

Ran 4 tests in 0.041s. FAILED (failures=4).
