# Facilitator first-cycle notes (grok, Dispatch 20:30 PT 2026-11-30)

- Facilitator: grok grok-4.6, context ctx-fac-grok-20261130-2030. Dispatch one-shot. Picker PICK grok (`.mob/records/process/seat-picker/2026-11-30-facilitator-grok-2030.txt`; source `%USERPROFILE%/.mob-dispatch/facilitator-grok-2026-11-30-2030-picker.txt`; copilot and cursor also eligible). Recorded override exclusions: claude (weekly limit until Dec 1 10 PM PT), qwen (D332 memory peak), agy (delete guard not enforced), codex (no write seats until card 305). Probe 2026-12-01T03:45:14Z (Dispatch picker).
- Previous run ctx-fac-grok-20261130-1750 stopped by Dispatch at 20:28 PT (PID, not by name) under the owner product-only rule. Outcome row: stopped by Dispatch: owner product-only rule. Duration 9378 s (launch 2026-12-01T01:51:42Z to stop 2026-12-01T04:28:00Z).
- Two leftover commits were already on origin at pickup: 5d8af61 and 2b1bcdf (push-log 0003bbc..2b1bcdf, start 04:28:48Z, end 04:30:22Z, 94 s, rc 0). Local origin/main tracking ref caught up; `git ls-remote` = 2b1bcdf. Uncommitted leftover: coach seat-use rows for those two cycles, plus that push-log pair.
- Coach at pickup: WARN, open-FAILs=none, AC-361 resolved, CC-017 cleared, open WARN AC-362 (stale HANDOFF/MOB). last.md audited fac-1750-ac361-inventory (2b1bcdf) at 2026-12-01T04:35:00Z. Fallback coach live. Claude weekly limit until Dec 1 10 PM PT. One facilitator, one coach.
- Inbox at start: `open entries: 51; unparsed lines: 0` (`inbox_open.py`). New owner standing rules: product only (20:30), retros four categories / product items only on the board (20:31), ESUC Dimensions of Difficulty on every story apply now before card 166 (20:32).
- Locks: none checked by name; no stale lock acted on. Duplicate sessions: none stopped. No process killed.
- Owner rulings applied (D299): product-only during sprints; process-change ideas wait for the retro; process work only if strictly required to unblock product already in flight, and then only that minimal unblock; ESUC is a direct ruling to apply now, before further work on card 166.

## Parked for the retrospective (no further work this run; no new process cards)

- Card 556 remaining D335 criterion 2/3 BLUE and related process repairs
- Card 551 trail with interrupts:536, ship, sign-off, retro
- Card 548 remaining D302 retro voices before GitHub Done
- Coach-ledger side fixes
- Muse coach FileNotFoundError follow-ups
- Open process coach findings (including WARN AC-362 as a process status-file finding; process FAILs and checklists)
- At the next retro, list every process/tooling card on the board (556, 554, 553, 551, 550, 549, 548, 542, 541, 538, 534, 530, 527, 524, 523, 520, 515, 514, 468, 465, 440 and the other non-product tooling cards), move each into the retro as a team/organization/individual item, and take it off the board (20:31 ruling)

## ESUC (done this run)

- RED 64c7247, GREEN 0557acb on origin (push 70718e0..0557acb, rc 0, 93s after a first refuse on untracked esuc-red.txt home paths).
- Card 166 answers on issue #166: Environment no, Scope no, Unknown no, Communication no.
- Process coach FAILs AC-363/364/366/367/368/370/371/372 parked for retro under the 20:30 product-only rule.

## Next

Product card 166. Land parts 1 and 3 from `card-166` / `wt-166` at ee5416d onto current main, test-first, default-off flag, non-author review. Part 2 grammar/cheat-sheet re-freeze still owed. ESUC GREEN still needs a non-author review.
