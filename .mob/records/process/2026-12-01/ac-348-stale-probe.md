# AC-348: facilitator launch row used a pre-cycle probe (Dispatch one-shot)

- **Finding:** AC-348 (cycle fac-1750-launch). ctx-fac-grok-20261130-1750 launched at 2026-12-01T01:51:42Z citing probe 2026-11-30T22:44:43Z. Commit 7e914a2 (the launch row) is 01:52:15Z, after the session was already running.
- **Cause:** Dispatch starts the one-shot facilitator, then the facilitator records the launch row. The picker file `%USERPROFILE%/.mob-dispatch/facilitator-grok-2026-11-30-1750-picker.txt` already named PICK grok on that 22:44:43Z probe. A session cannot commit its own launch row before Dispatch starts it.
- **What this run can still do:** (1) record the deviation here; (2) take a fresh pool probe after the 01:54:25Z verdict and commit it before any later seat; (3) every later seat of this run commits its launch row before the seat starts; (4) a guard `scripts/check-seat-launch.py` refuses a probe older than 60 minutes or a missing launch row.
- **Not claimed:** this facilitator session cannot rewrite 7e914a2 to predate its own start.
