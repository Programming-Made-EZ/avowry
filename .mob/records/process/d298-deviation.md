# D298 deviation: two writing seats at once (coach FAIL AC-039; written 2026-11-27T22:12:02Z from date -u)

At 22:06:52Z the facilitator launched two writing seats on the main checkout at the same time: ctx-ds1 (the plain-words summaries, .mob/records/discussion-summaries.json) and ctx-dr1 (the red tests, tests/test_decisions_split.py). They wrote different files, but the agreement allows parallelism only for voting: all writing is serial on main in the one checkout, with no per-seat worktrees (TEAM_WORKING_AGREEMENT.md line 79, the product owner's ruling of 2026-11-04, card 230), and the red was committed (c7e3fc9) while ctx-ds1 was still writing.

Cause: the facilitator treated "different files" as "independent" and ran two writers on one checkout to save time.

Repair: c7e3fc9 holds no change to discussion-summaries.json (checked with git show --stat). ctx-ds1 finished (39 summaries, D258 to D298 without D278 and D285; seat-use outcome row added) and its work is committed on its own. The summaries carry no decision number, commit hash, file path or personal name (checked by a scan before the commit).

From here on, writing seats run one at a time on main, in the one checkout; only voters (read-only) run in parallel (line 79). Correction 2026-11-27T22:14:15Z (coach WARN AC-041): the first version of this record said parallel seats could run in their own worktrees, citing the older D22 text; line 79 rules that out.
