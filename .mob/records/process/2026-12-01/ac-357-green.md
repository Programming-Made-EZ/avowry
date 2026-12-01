# AC-357 GREEN: salvage findings.json without deleting history

Command at this GREEN (tests unchanged from RED `450c6e5`; `git diff 450c6e5 -- tests/test_coach_ledger.py` empty):

    python -m unittest tests.test_coach_ledger -v

    test_check_accepts_repaired_ledger ... ok
    test_check_refuses_malformed_findings ... ok
    test_repair_merges_pending_without_dropping_history ... ok
    test_salvage_recovers_extra_brace_and_raw_newlines ... ok
    Ran 4 tests in 0.094s
    OK

`scripts/check-coach-ledger.py` salvages extra `},` tokens and raw newlines, field-merges `findings-pending.json` plus supplied rows, writes valid JSON, and refuses a malformed ledger.

Live repair is the facilitator preserving coach output (CC-015): run `--repair` against `%USERPROFILE%/.mob-coach/avowry` with extra rows AC-358 and AC-359 from the cycle 403/404 replies. The backup is `findings.json.bak-before-repair`. Pending becomes `[]`.

CC-016 this GREEN loop:
- Full-pool probe 2026-12-01T03:45:14Z taken after the cycle-404 verdict (03:45:00Z) and written under `.mob/records/probes/2026-12-01.jsonl`.
- Replacement launch rows `ctx-556-BLUE-1b-{grok,copilot,codex,cursor}` cite that probe (`probe_taken_at` 03:45:14Z). PICK copilot / PICK grok,codex,cursor.
- No BLUE-1b process is started until this commit is on HEAD. Then `check-seat-launch.py` and `check-seat-started-after-launch-commit.py` run before each seat.

`python scripts/check-red-before-green.py --sha 450c6e5` and this GREEN both exit 0.
