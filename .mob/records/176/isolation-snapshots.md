# Card 176 isolation snapshots (committed 2026-12-01)

These five untracked files sat in `.mob/records/176/` from 2026-11-07 until this commit. Card 176 is Done. They are not card 166 work.

## Who wrote them

The card 176 facilitator, on 2026-11-07, as isolation evidence that each writing seat ran in its own worktree and left the main checkout untouched. Same pattern as the committed `main-checkout-before*.txt` files on cards 178, 196, 197, 266, 299, 313 and 324.

## What each file holds

| file | written | contents | meaning |
| --- | --- | --- | --- |
| main-checkout-before-red.txt | 2026-11-07 20:18 PT | `dc2db36` | main HEAD before the red seat; matches red-record.md (production tree still `dc2db36`) |
| main-checkout-before-red-revision.txt | 2026-11-07 20:32 PT | `ed135f7` | main HEAD before the red-revision seat (the pending red itself) |
| main-checkout-before-green.txt | 2026-11-07 20:30 PT | `ed135f7` | main HEAD before the first green seat |
| main-checkout-before-green2.txt | 2026-11-07 20:34 PT | `ed44d13` | main HEAD before the second green seat (red revision 1) |
| main-checkout-before-e.txt | 2026-11-07 21:22 PT | dirty `seat-use.jsonl` plus `115be5c` | main HEAD before characterisation E; retro-input commit, seat-use already dirty from another card |

No home path. They belong in the trail as isolation evidence for a Done card, so they are committed now rather than left to `git clean`.
