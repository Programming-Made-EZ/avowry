# AC-355: push of 2cf84c7 after an open FAIL

Root cause: after cycle 398's FAIL AC-354 at 02:50:00Z, the facilitator pushed `2cf84c7` at 02:51:08Z (push-log rc 0, 91 s). Dispatch says push every commit right after writing it, and pre-push `--require-verdict` passed because state.json already covered line 398. The stop-the-line ruling wins: while a FAIL is open, do not push. The launch-row commit itself was valid; the defect is the push timing.

Repair already in force: `1adb335` and `044ad30` stay unpushed. No further push until a PASS/WARN verdict with open-FAILs=none. This note is the committed root-cause record. The mob can apply the stop-the-line ruling without an owner waiver (owner: fix root causes; do not wait on the owner for anything the mob can decide).

BLUE-1 seats remain unstarted. Launch rows on `2cf84c7` are launch-intent only; the guard reports `not started` for all four contexts.
