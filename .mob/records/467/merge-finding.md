# Card 467: a merge finding before the gate (written 2026-11-28T19:20:15Z from date -u)

After main was merged into card-467 (d04b357), `python -m unittest tests.test_rerank_note_467` gave 37 OK and 1 failure: test_every_other_runbook_line_is_unchanged. The red pinned every line of docs/mob/STARTUP.md as it stood at the red (52 lines, by SHA-256); since then main appended a rule line to section 7 (the AC-189 FILE WRITING rule, commit b9fb589), which git merged cleanly, so the merged file has one line the pin does not know.

Cause: the guard pinned the whole runbook, wider than the card's scope (section 5 only). Any later card that edits the runbook would break it.

Decision (the facilitator): the guard is narrowed to section 5. The test checks that section 5 holds Note 1's bullet directly after its first bullet, and that every other line of section 5 equals the pinned lines; lines outside section 5 are not pinned. The test author makes the change in a fresh context on its own probe; the gate runs after it.

Next: the guard narrowed by the test author, started by the facilitator after the coach's verdict on this note (D308, AC-099).
