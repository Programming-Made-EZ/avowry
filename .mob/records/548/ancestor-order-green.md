# Card 548 AC-339 GREEN: ancestor-order guard

`python -m unittest tests.test_task_force_ancestor -v` — 9 tests, 9 OK, 10.251 s.

Live:

```
python scripts/check-task-force-ancestor.py --repo . --card 548
Card 548: recorded exception for 323180f (task-force.md was not an ancestor of first work)

python scripts/check-task-force-ancestor.py --repo . --card 556
Card 556: task-force.md committed before first work
```

Green: `scripts/check-task-force-ancestor.py`, `.mob/records/process/task-force-ancestor-exceptions.json` (548 / 323180f only). Index check never reads the exception file. Checklists `cycle.md` and `ready.md` name the gate. TEAM_WORKING_AGREEMENT.md D302 names the detector.

Next: wake the fallback coach on this green; if AC-339 clears, mark card 548 Done.
