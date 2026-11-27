# D298 deviation: two writing seats at once (coach FAIL AC-039; written 2026-11-27T22:12:02Z from date -u)

At 22:06:52Z the facilitator launched two writing seats on the main checkout at the same time: ctx-ds1 (the plain-words summaries, .mob/records/discussion-summaries.json) and ctx-dr1 (the red tests, tests/test_decisions_split.py). They wrote different files, but the agreement allows parallel seats only for independent tasks in their own worktrees (TEAM_WORKING_AGREEMENT.md, Bishop's Law, line 79), and the red was committed (c7e3fc9) while ctx-ds1 was still writing.

Cause: the facilitator treated "different files" as "independent" and ran both on one checkout to save time, without a worktree for either.

Repair: c7e3fc9 holds no change to discussion-summaries.json (checked with git show --stat). ctx-ds1 finished (39 summaries, D258 to D298 without D278 and D285; seat-use outcome row added) and its work is committed on its own. The summaries carry no decision number, commit hash, file path or personal name (checked by a scan before the commit).

From here on, writing seats run one at a time on a checkout; parallel seats run only in their own worktrees.
