# The cursor facilitator's picker output does not match its committed inputs (coach WARN AC-324; written 2026-11-30T06:05:35Z from date -u)

67398cc committed both the picker output (2026-11-30-facilitator-cursor.txt: cursor ELIGIBLE, probe 02:45:31Z, PICK cursor) and the probe row it cites (cursor at 02:45:31.033682Z: ok false, state unavailable, "setup error: missing ['1']"). lru_pick.py marks a service whose newest probe row is not ok as "not eligible", so that output cannot come from those inputs.

Replay: the facilitator extracted exactly what 67398cc committed (the two probe files, seat-use.jsonl and lru_pick.py) with git archive into a scratch folder and ran the same command (lru_pick.py --seats 1 --write --exclude claude). Output: 2026-11-30-facilitator-cursor-replay.txt beside this file: cursor "not eligible: probe unavailable", PICK muse.

So the rotation to cursor was not the picker's choice: either the picker ran before the 02:45:31Z cursor row was written (the cursor facilitator was the session that was itself probed) and was not re-run, or the output was written by hand. Either way the launch should have gone to muse, or recorded an override. The rule kept: the picker runs after the probe it cites, its output is committed unedited, and the coach checks the PICK line against the committed probe rows.
