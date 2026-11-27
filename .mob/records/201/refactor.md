# Card 201 refactor steps (facilitator, 2026-11-27 about 04:00Z)

No refactor step was taken after either committed green; each was followed directly by the next red. That breaks the agreement's rule (a refactor commit, or a recorded "no refactor needed because ...", after each green, before the next red or Done). The record below states what each refactor step should have recorded; it is written late, not at the time.

- After green d8f5e0b (round 1): a refactor WAS needed: the converter carried dead code (review.md finding 6: an unused had_trailing_nl and two branches computing the same thing). It was removed inside green round 2 (41e7220) under R201-1, not as its own refactor step.
- After green 41e7220 (round 2): a refactor IS still needed: two lines of new dead code (review-2.md finding 4, convert-holdout-to-avow.py about lines 124-125 and 128). No refactor step ran; red round 3 (9bee835) followed directly. The removal is the refactor step after the round 3 green, staffed to the 18:48 and 18:52 rulings, before any further red or Done.
