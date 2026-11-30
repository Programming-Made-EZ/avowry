# Card 548 AC-339 RED: ancestor-order guard

Watched 2026-11-30T21:56Z UTC on HEAD 90edb55.

```
python -m unittest tests.test_task_force_ancestor -v
```

9 tests, 9 FAIL, 7.424 s. Every failure is `can't open file '.../scripts/check-task-force-ancestor.py': [Errno 2] No such file or directory` (exit 2). That is the right reason: the guard does not exist yet.

Given/When/Then is on each test. Criterion: refuse first work unless `.mob/records/NNN/task-force.md` is already in an ancestor commit; record the 323180f exception so history is not rewritten.

Next: green implements `scripts/check-task-force-ancestor.py` and the exceptions JSON, started by the facilitator.
