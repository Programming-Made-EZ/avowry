# ESUC GREEN review disposition (copilot ctx-166-esuc-q, CHANGES)

Copilot reviewed 0557acb (non-author). Raw reply: `.mob/records/166/esuc-review-copilot.md`.

## Finding 1 — not adopted

`check_card(..., required=False)` is the TWA D258 staged rewrite: existing archive cards are rewritten when next refined. Making every live Ready card fail without Dimensions would fail the board archive until every open story is rewritten, which the 20:32 ruling did not ask for. New drafts still use `required=True` in `new_card.check_draft`. Test: `test_a_live_card_with_no_dimensions_lines_is_left_for_the_next_refinement`.

## Finding 2 — not adopted

Owner 20:32 and D258 require Dimensions on every *story*. Contract cards are not stories. `check_draft` still returns early for Shape: Contract after the Enables check.

## Finding 3 — adopted

Mitigation forms were prefix-only. Scope now requires two `#N, #M` issue numbers; Unknown is a single `spike #N`; each pattern is end-anchored. Tests cover trailing junk, a one-number Scope, and four valid yes forms.
