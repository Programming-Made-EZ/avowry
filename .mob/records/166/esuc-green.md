# Card 166 ESUC GREEN (owner ruling 2026-11-30 20:32 PT)

Command: `python -m unittest tests.board.test_story_persona tests.board.test_board_newcard -v`

Parent: 64c7247 (RED). Ran 30 tests in 0.387s. OK.

GREEN keeps the four RED tests and adds `test_four_no_answers_pass`. Production:

- `scripts/check-story-persona.py` `check_dimensions`: missing answer and yes-with-no-fix refused
- `scripts/board/new_card.py` `check_draft` requires the four lines on Story drafts
- `scripts/board/CARD.template.md` four-line ESUC field
- `TEAM_WORKING_AGREEMENT.md` D258 names the Ready check and the 20:32 ruling
