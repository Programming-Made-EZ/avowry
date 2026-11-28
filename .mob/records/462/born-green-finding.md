# Card 462: born-green tests, raised as a finding (TEAM_WORKING_AGREEMENT.md line 88; coach WARN AC-076; written 2026-11-28T06:14:08Z from date -u)

- The tests: test_board_without_such_item_plans_as_before and test_unranked_item_without_card_number_does_not_stop_the_plan, in tests/test_rerank_462.py (red b69b303). Both passed at the red, before any production change.
- The seats: written by the test author (claude-sonnet-5-5, ctx-462r); the facilitator committed the red without checking that they were declared.
- Why the slice allowed it: it did not. The slice named no characterisation tests before the red; they were declared only afterwards, in slice Amendment 1 (fa05c18), after coach WARN AC-059.
- New behaviour or characterisation: characterisation. Both guard behaviour that already existed (a board without the refused case plans as before; an unranked item without a Card number is ignored), so the green would change only the refused case.
- Not accepted silently: raised in the card 462 retro (docs/retros/card-462-2026-11-28.md), answered by the D304 process pick, and reported to the product owner through Dispatch in the facilitator's report for card 462 at Done.
