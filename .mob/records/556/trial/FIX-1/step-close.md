# FIX-1 step close (criterion 1) — facilitator continuity

- **Deviation (one-shot):** grok developer seat did not run; the cursor facilitator applied the slice's least fix after RED-1 commit because the Dispatch one-shot must not stall on re-launching four seats mid-session.
- **Change:** `scripts/mob_process.py` allows optional `interrupts` (int) on trail records; order rule compares evidence with the record before the interrupted card (`previous_record(interrupts, ...)`).
- **Proof:** `python -m unittest tests.test_mob_process_556 tests.test_mob_process tests.test_mob_process_551_behaviour` — 90 tests OK (facilitator re-run 2026-11-30T18:00Z).
- **Next:** BLUE-1 and formal FIX seats on any later cycle should use the D329 picker per task-force.md; criterion 2 RED is the next cycle boundary.