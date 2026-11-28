<!-- claude-sonnet-5-5, ctx-463rd; time read from `date -u` when this file was started: 2026-11-28T10:01:14Z -->
# Card 463 retro voice: developer (green, refactor)

Seats I held: green (ctx-463g) and refactor (ctx-463f), both fresh claude sonnet, worktree ~/projects/wt-463. This voice is from those two records and the review, not from memory of the runs.

## 1. What held and what failed

Held:
- The green passed 10 of 10 tests first time (green-record.md: "Ran 10 tests in 1.380s, OK"), the real retros folder exited 0, and loop_checklists.py showed only the 5 older decider.md findings. The architect's note (architect.md sections 1 to 4) was specific enough to implement without a design question, so no rework came from it.
- The refactor kept behaviour: old (beaacbd copy in a scratch folder) and new were byte-identical (cmp on stdout, stderr and exit code) on all six fixture runs (green-record.md, Refactor). The comparison earned its place. During the refactor one regex edit turned `\b` into a backspace character in a string; the 10 unit tests did not exercise that path, and the byte comparison caught it before I reported. The final record shows only the clean result, so this catch is my account and not in a file.
- QA's revert table (review.md) ran 45 reverts on the final script (29 caught by a test, 16 passed all; 9 of those became tests in Amendment 1), and the gate was green for this card (gate.md; the 15 Python failures are card #447's).

Failed:
- The line sat idle about 50 minutes after the green: the previous session's last turn ended right after the green records commit and the coach's PASS (07:57Z) with no next step, and nothing ran until a new session was woken at 08:46Z (sessions/2026-11-28-facilitator-732257e3.md: "nothing rolled on for about 50 minutes ... breaks D305 and D307"). My green record gave the facts but did not name the refactor as the next step or who starts it.
- Nine boundary reverts passed the first 10 tests (review.md rows I2, I3, N4, N5, D4 to D6, A5, X5). My green was written to the tests as they stood, so I could not have caught them, but I also did not raise the precedence and boundary questions before the red was frozen.

## 2. Process improvement for the next similar card

Improvement: end every green record with one line, "Next: <step>, started by <seat or session>, by <time read from date -u>", and have the seat that wrote it check the line is picked up. Outcome it should improve: no step of the line waits on nobody between a record and the next seat's first command. How it is observed afterwards: in the records, the gap between a green record's time and the first timestamped command of the refactor (or the next seat) is explained by a named wait, and no session note reports a stop with "no next step".

## 3. Follow-ups my role sees (to be filed by the facilitator; no #id yet)

- Anchor the `#id` check (at line end or after a colon) so a prose mention such as "(#447 lists them)" does not pass (review.md finding 4).
- Report undated retros (for example process-*.md) and a missing docs/retros folder on stderr instead of skipping silently (finding 5).
- Print `<file>: <reason>` for a missing or non-UTF-8 path instead of a traceback (finding 6).
- Add a fixture where the section after the follow-ups holds a bad bullet, to pin the section end (revert S2).
- Add a refactor step in the green-to-refactor handoff: run the old and new script on fixtures with control characters and escape sequences (\b, \t, \n) in the cmp set.

## 4. Keep or drop my role for the next similar card

Keep. The green and the refactor were two small separate steps with a hard comparison between them, and the byte-identical check caught a real slip that the tests did not. Keep the two seats fresh in separate contexts, with the handoff line from section 2 so the second one starts at once.
