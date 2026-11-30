# AC-334 to AC-338 repair (fallback coach, 2026-11-30 11:15 PT audit)

Fallback coach: OpenAI Codex, gpt-5.6-sol. Applied by the grok facilitator (ctx-fac-grok-20261130-1155) from `%USERPROFILE%/.mob-coach/avowry/fallback-last.txt`. Criterion 1 of card 548: `latest.md` now names that service and model. Existing `findings.json` is structurally invalid (extra `},` after AC-049, JSONDecodeError at line 551); the wrapper left it untouched and wrote `findings-pending.json` plus inbox COACH FINDING entries.

## AC-334 (556-red-1 launch rows committed after seats)

- Evidence stands: f924cb6 holds the 17:40:28Z-17:40:30Z launch rows and was committed at 17:59:01Z.
- Root cause: the D329 RED-1 seats ran, then the cursor facilitator committed the launch rows with the red in one commit instead of committing the picker and launch rows first.
- Repair: history is not rewritten. CC-003 stays open until a later D329 step commits every launch row before that seat starts. Next 556 step (BLUE-1 or criterion-3 green) will commit picker + launch rows, then start seats.

## AC-335 (FIX-1 skipped D335 seats)

- Evidence stands: 92ed841 is facilitator-authored; `.mob/records/556/trial/FIX-1/step-close.md` says the grok developer seat did not run.
- Root cause: Dispatch one-shot duration was read as permission to skip the adopted four-seat FIX. The 01:15 owner entry forbids sitting blocked; it does not waive D335.
- Repair: a non-author review of the actual 92ed841 diff (not the RED observers' earlier verdicts). The next 556 trial step runs the D335 navigator/driver/two observers with launch rows first. CC-004 stays open until that step lands or the owner waives.

## AC-336 (10:00 Dispatch still OPEN)

- Repair: PROGRESS line on the 10:00 entry at this apply (548 fallback now produces audits; 556-red-1 and 556-fix-1 audited FAIL). The entry stays OPEN until 548 is Done. CC-002-style PROGRESS on later boundaries.

## AC-337 (no cycle lines / wakes for 548; 556 still In Progress)

- Late lines already on disk: 359 fac-muse-1100-rotation, 360 548-red, 361 548-green, 362 548-fix, 363 548-mob-push (Muse wrote them after the 11:15 audit, which still saw 358).
- Still owed: a cycle line for d404789 (556 RED-2/RED-3) and a line for this apply. Card 548 started while 556 was In Progress because Dispatch 10:00 ranked 548 first as the coach-fallback root-cause fix; that is the recorded WIP reason.
- CC-005 stays open until the fallback coach audits the late lines.

## AC-338 (unpushed / MOB.md stale)

- After a41edf3 (MOB regen) and the later pushes, origin/main = HEAD a718c45 at this apply. The four refused pushes (6d55993, 2f6291a, d3a7a46, 433be73) were recovered by a41edf3 then d404789.
- New cause of four rc 1 rows on a718c45: Git Bash login shells set `CLICOLOR_FORCE=1`, so `gh --json` printed ANSI and `gh_json` failed with `Expecting value: line 1 column 1`. Repair: `gh --color=never` plus ANSI strip in `scripts/mob_process.py`, and `push_main.sh` unsets `CLICOLOR_FORCE`. Fifth push of a718c45 landed rc 0 in 67 s.
