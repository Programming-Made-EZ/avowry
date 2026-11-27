# Any Decider

When: whenever a Decider runs: at refinement, at a cycle boundary, at a retro, or for any process or content question (owner rulings 2026-11-27 08:49 and 10:02 PT: the mob settles waking, retro and board mechanics, rotation, permission scoping and content choices itself, by Decider). The loops that run one point here; the protocol itself is the agreement's Decider protocol section, and the record format is docs/decisions/DECIDERS.md.

- One concrete proposal, committed as a file, ending with the CITE instruction. Evidence: the proposal file named in the Decider record.
- The voters are the declared roles of the card's task force (for a process question: architect, dev and qa), each filled by a probed model in its own fresh context (`decider.py --roles ROLE=MODEL,...`); the facilitator votes only when it fills a declared role. Two qwen roles never share one vote (one local model slot). Evidence: the probe taken for the Decider and the ballots.
- A qwen role is a heavy run (D289): the other mobs' heavy-*.lock files are checked by PID first, heavy-avowry.lock is taken and released, and the lock lines go in the record. Evidence: the lock lines in the Decider record.
- Each ballot reads `<role> (<model>): vote (reason)`. A ballot counts only when its CITE copies six or more words of the proposal exactly (D171); an uncounted ballot is re-asked once, and if it is still uncounted the role is filled by the next seat in least-recently-used order. Evidence: decider-result.json's counted_seats.
- No role is absent without probe evidence. Evidence: the probe taken for the Decider.
- The tally line in the record is copied from decider-result.json (result, counted seats, counts), never retyped, and names every uncounted role. Evidence: the tally in the Decider record. Card: #23
- The record is appended to its area file under docs/decisions/, gets one entry in docs/decisions/areas.json, and the index is rebuilt (`python scripts/build-decisions-index.py`, checked by `python scripts/check-decisions-index.py`, which the pre-commit hook runs). Gate: `scripts/check-decisions-index.py`.
