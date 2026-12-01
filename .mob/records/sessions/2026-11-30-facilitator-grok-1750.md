# Facilitator first-cycle notes (grok, Dispatch 17:50 PT 2026-11-30)

- Facilitator: grok grok-4.6, context ctx-fac-grok-20261130-1750. Dispatch one-shot. Picker PICK grok (`.mob/records/process/seat-picker/2026-11-30-facilitator-grok-1750.txt`; source `%USERPROFILE%/.mob-dispatch/facilitator-grok-2026-11-30-1750-picker.txt`; muse also eligible). Recorded override exclusions: claude (weekly limit until Dec 1 10 PM PT), qwen (D332 memory peak), agy (delete guard not enforced), copilot (quota-reached), cursor (probe unavailable), codex (no write seats until card 305). Probe 2026-11-30T22:44:43Z (Dispatch picker).
- Coach: fallback path is live (OpenAI Codex / gpt-5.6-sol). state.json last_audited_line 390 at 2026-12-01T00:40:37Z. Claude weekly limit until Dec 1 10 PM PT. One facilitator, one coach. Seat-use has coach launch rows at 00:39Z (coach-muse-2026-12-01 and coach-codex-2026-12-01) with no outcome rows; muse could not start (FileNotFoundError). No coach process is running at this launch.
- Inbox at start: `open entries: 37; unparsed lines: 0` (`inbox_open.py`).
- Locks: none checked by name; no stale lock acted on. Duplicate sessions: none stopped.
- Owner ruling applied (verbatim, 21:22 PT entry): FAILs are the mob's to fix; do not wait on the owner.
- Previous run ctx-fac-grok-20261130-1350 (8d47c68) resolved AC-343..347, did not start 556 BLUE-1. Idle gap 16:38-17:48 PT (NEXT FACILITATOR NEEDED sat with no facilitator); noted under the 07:05 watchdog entry.
- Next: Muse coach FileNotFoundError root cause (TDD) and coach outcome rows; confirm fallback coach audits HEAD; then card 556 BLUE-1 through D335.

## AC-349 / AC-348 (this commit)

- Muse root cause: `Popen(["muse"])` FileNotFoundError on Windows; wrapper is `%LOCALAPPDATA%\Programs\muse\muse.cmd` (same path `muse_write.py` already uses). `resolve_muse_executable` plus outcome rows on start failure, timeout, unusable reply, and success. Flush inbox-pending after apply.
- Live proof: resolved path ends with muse.cmd, `Popen([resolved, "--version"])` rc 0. Outcome rows backfilled for 23:19Z, 00:39Z and 01:53Z.
- AC-348: Dispatch one-shot cannot pre-commit its own launch row; `scripts/check-seat-launch.py` refuses a missing row or a probe older than 60 minutes. Fresh probe `.mob/records/probes/2026-12-01.jsonl` after the 01:54:25Z verdict.
- Coach DID audit HEAD of 7e914a2 (line 391, last_audit_utc 2026-12-01T01:54:25Z) via Codex after Muse FileNotFoundError. Open FAILs AC-348, AC-349 until this re-audit.
- Tests: `python -m unittest tests.test_coach_fallback tests.test_seat_launch_guard` 28 OK.
- inbox_open.py: open entries: 40; unparsed lines: 0.
- Next after this cycle's wake: if coach clears AC-348/349, start 556 BLUE-1 (developer is not grok facilitator). A coach FAIL stops the line.

## After line 392 (cursor fallback coach, 18:10 PT)

- Wake: Claude copy ff87a5fa blocked, stopped by id. LRU pick cursor (not muse). Outcome success 124.4s. Verdict WARN fac-1750-ac349 open-FAILs=none. AC-348 and AC-349 resolved. WARNs AC-350, AC-351.
- Push 492ad95 via Git Bash push_main.sh rc 0, 99s; origin/main = 492ad95.
- This commit: no-refactor record, HANDOFF/latest refresh (AC-350), post-hoc RED on 7e914a2 (AC-351), cursor coach seat-use rows, push-log.
- Next: cycle + wake this records commit, then 556 BLUE-1 if still no open FAIL.

## After line 393 wake (Muse live start, then 429 false-success)

- Muse started at 02:15:15Z (AC-349 start-path live; no FileNotFoundError). 228.3s then 429 quota exhausted. `coach_reply_usable` treated the brief echo as a verdict; last_audited_line stayed 392; cannot push 04b0943.
- AC-352: TDD fix requiring a real `COACH VERDICT PASS|WARN|FAIL`; 429 without it tries the next candidate.
- Next: commit AC-352, cycle, wake (usable coach must audit 393 and 394), push, then 556 BLUE-1.

## AC-352 RED/GREEN and live Muse skip

- Coach FAIL on 7f2bed0 (combined RED/GREEN). RED f49f345 tests-only (3 ERROR, script missing). GREEN 4786ca3 production-only. Coach 18:32 PT WARN open-FAILs=none; AC-352 resolved.
- Live AC-352: Muse launched at 02:30:40Z, failed 5.4s without a verdict; Codex then succeeded 109.8s.
- This commit: no-refactor of 4786ca3; HANDOFF/latest/MOB refresh (AC-353); coach seat-use rows.
- Next after this wake+push: 556 BLUE-1 through D335.
