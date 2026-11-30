# Card 551 slice (written after the fix, 2026-11-30, coach WARN AC-333)

Retroactive, like task-force.md beside it: the slice the repair followed, written down now.

- Scope window: scripts/mob_process.py run_check, the one line that sets the retro check's maximum (`max(issue numbers) + 50`), and a helper that also reads the leading digits of the board files' names; nothing else in the check changes.
- Contract table (D312 (a)): the maximum's inputs are the closed issues' numbers (as today) and the board folder's file names (new); value types: a name with leading digits (a card), a name without (not a card, ignored: MILESTONE-*.md, README-style files), no board folder or an empty one (the limit stays the highest issue plus 50).
- Criteria, one per cycle, cap 1 cycle each (3 in all, D175): 1 an open card's retro passes; 2 the limit is the highest card on the board or closed, plus 50, and one above is refused with the exact line; 3 with no board files the limit is today's.
- Hostile inputs: a board name without digits (ignored), a missing board folder (as empty), a retro naming a card far above the board (refused).
- Evidence: the behavioural red (3307ae1) fails criteria 1 and 2 on the code before the fix (367aaf3) and passes criterion 3; all three pass on main; the non-author review accepted it (9bc1928).
