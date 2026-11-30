# Card 548 exception: task-force.md was not an ancestor of first work (AC-339)

- Finding: AC-339 / CC-006. Rule (D302): the task-force record must be committed before the first work commit; rewritten or same-commit ordering does not satisfy the rule. Git history is never rewritten to make the record look earlier.
- Evidence: `323180f` (`Card 548 RED: coach fallback tests ...`, 2026-11-30 11:02:21 -0800) added both `.mob/records/548/task-force.md` and `tests/test_coach_fallback.py` (111 lines). `git log --diff-filter=A --follow -- .mob/records/548/task-force.md` names only 323180f.
- Root cause: the Muse one-shot facilitator wrote the roster in the same commit as the first RED tests, reading Dispatch duration as permission to skip the D302 ancestor order. Independence of review and product-manager sign-off later landed (agy ctx-548q ACCEPT; qwen ctx-548pm SIGN-OFF) and do not repair the order.
- Repair: history is not rewritten. This exception is recorded. `scripts/check-task-force-ancestor.py` (RED in this cycle) refuses a later card whose first work is staged without `task-force.md` already in HEAD, and refuses a history in which roster and first work share a commit unless that work sha is listed here.
- Exception (history check only; the index check never consults it):

```
card: 548
first_work: 323180f
reason: task-force.md and tests/test_coach_fallback.py landed in 323180f; history is never rewritten (D302)
```

The machine-readable copy is `.mob/records/process/task-force-ancestor-exceptions.json`, committed with the green.

Next: `python scripts/check-task-force-ancestor.py --repo . --card 548` must print the recorded-exception line once the green lands; `python scripts/check-task-force-ancestor.py --repo . --card 548 --index` must still refuse a new same-order slip.
