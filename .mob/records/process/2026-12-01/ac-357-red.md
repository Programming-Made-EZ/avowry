# AC-357 RED: salvage a malformed findings.json without deleting history

Coach FAIL AC-357 / CC-015 (cycle 403, `2ec8469`, 2026-12-01T03:31:33Z): `%USERPROFILE%/.mob-coach/avowry/findings.json` does not parse as a JSON array. Extra `},` tokens sit between objects (first at the former line 551) and some evidence strings contain raw newlines. `json.loads(..., strict=False)` still fails. Later findings live only in `findings-pending.json`, which is incomplete (AC-357 still WARN; AC-358 missing).

Root cause: `apply_fallback_outputs` leaves a broken `findings.json` untouched and writes new rows to `findings-pending.json`. No salvage path reconstructs the canonical array, so the split ledger persists across card-556 audits and the WARN escalates.

The durable rule (CC-015): a salvage must recover every historical id, merge pending and supplied rows by field (never drop a recovered object), write valid JSON, and a check must refuse a malformed ledger.

`python -m unittest tests.test_coach_ledger -v` against parent HEAD (script absent):

    Ran 4 tests
    FAILED (errors=4)

Each test ERROR in setUp:

    FileNotFoundError: scripts/check-coach-ledger.py is missing

This commit is tests and this record only.
