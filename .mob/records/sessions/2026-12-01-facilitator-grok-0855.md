# Facilitator first-cycle notes (grok, Dispatch 08:55 PT 2026-12-01)

- Facilitator: grok grok-4.6, context ctx-fac-grok-20261201-0855. Dispatch one-shot. Picker PICK grok (`.mob/records/process/seat-picker/2026-12-01-facilitator-grok-0855.txt`; source `%USERPROFILE%/.mob-dispatch/facilitator-grok-2026-12-01-0855-picker.txt`; copilot and cursor also eligible). Recorded override exclusions: claude (weekly limit until Dec 1 10 PM PT), qwen (D332 memory peak), agy (delete guard not enforced), codex (no write seats until card 305; quota reached until Dec 5 11:55 AM); muse quota-reached. Fresh probe 2026-12-01T16:56:04Z.
- Previous run ctx-fac-grok-20261201-0655 handed off at 08:24 PT (246ee8a on origin). Outcome row: success. Duration 4986.1 s (launch 2026-12-01T15:00:09Z to 2026-12-01T16:23:16Z).
- Uncommitted leftover at pickup:
  - Coach seat-use rows for the 16:25-16:26Z cursor coach wake after 246ee8a (launch 16:25:08Z, success 16:26:52Z, 104.3 s), plus that push-log pair (246ee8a, start 16:27:16Z, end 16:29:13Z, 117 s, rc 0). Writer: ctx-fac-grok-20261201-0655, after its last commit.
  - Other untracked leftovers already present: `.mob/records/166/link-in-the-map-bench-review-copilot-{start,end,raw}.txt`, `.mob/records/228/body.tmp`, `.mob/records/234/scratch/`, `.mob/records/237/trial/runs/*.session.jsonl`, `.mob/records/556/trial/**` and `review-raw.txt`, `.mob/records/probes/2026-11-30-1755-fac.jsonl`, `.mob/records/probes/muse-reset-2026-11-16.jsonl`. Left as-is (scratch / parked-card trial raw). Not deleted.
- Coach at pickup: FAIL, open-FAILs=AC-364,AC-366,AC-367,AC-368,AC-370,AC-371,AC-372,AC-374,AC-378,AC-379,AC-380,AC-381,AC-382,AC-383,AC-384,AC-385,AC-386; open WARN AC-365, AC-373, AC-377. latest.md audited fac-0655-handoff (246ee8a) at 2026-12-01T16:28:00Z. Owner 20:30 and Dispatch: process-rule findings wait for the retro; a coach FAIL on product work stops the line. All listed FAILs are process-rule (probe/exclusion wording, stop-the-line/push/checklist around launch-row timing, missing refactor record). Parked. Fallback coach live. Claude weekly limit until Dec 1 10 PM PT. One facilitator, one coach.
- Inbox at start: `open entries: 72; unparsed lines: 0` (`inbox_open.py`). New since 0655 launch already logged by 0655 (AC-381 through AC-386 and 08:22 PT NEXT FACILITATOR NEEDED). Owner standing rules 20:30/20:31/20:32 remain in force.
- Fresh probe 2026-12-01T16:56:04Z: copilot, cursor, grok, qwen ok; claude weekly limit (resets Dec 1 10pm PT); agy unavailable; muse quota-reached (resets 2026-12-07T00:00:00Z); codex quota-reached (resets Dec 5 2026 11:55 AM).
- Locks: `%USERPROFILE%/.mob-locks` present and empty. No stale lock acted on. Duplicate sessions: none stopped. No process killed.
- Owner rulings applied (D299): product only during sprints; process-change ideas wait for the retro; process work only if strictly required to unblock product already in flight, and then only that minimal unblock. Next: card 166 part 2 (GRAMMAR.md / cheat-sheet re-freeze and LLM check).

## Parked for the retrospective (no further work this run; no new process cards)

- Card 556 remaining D335 criterion 2/3 BLUE and related process repairs
- Card 551 trail with interrupts:536, ship, sign-off, retro
- Card 548 remaining D302 retro voices before GitHub Done
- Coach-ledger side fixes
- Muse coach FileNotFoundError follow-ups
- Open process coach findings: AC-364, AC-366, AC-367, AC-368, AC-370, AC-371, AC-372, AC-374, AC-378, AC-379, AC-380, AC-381, AC-382, AC-383, AC-384, AC-385, AC-386; CC-018 through CC-021; WARN AC-365, AC-373, AC-377
- AC-379/380/381/384 treated seat_log launch-row timestamps as process start. Actual copilot processes started after the launch commits were on origin. AC-385/386 follow from that. Parked.
- At the next retro, list every process/tooling card on the board (556, 554, 553, 551, 550, 549, 548, 542, 541, 538, 534, 530, 527, 524, 523, 520, 515, 514, 468, 465, 440 and the other non-product tooling cards), move each into the retro as a team/organization/individual item, and take it off the board (20:31 ruling)

## Next

1. Card 166 part 2: GRAMMAR.md / cheat-sheet re-freeze Decider, then tests that the pages describe the source map and `avowry trace` instead of AvowAttribute, then LLM check with seats that have quota (grok, copilot, cursor). Test-first, default-off flag `link-in-the-map` where user-impacting, non-author review.
