# D286: adopt card 201 with its task force and scope

Proposer: the facilitator, 2026-11-27 time not recorded; committed 02:52:41Z, as Avowry resumes (owner ruling 2026-11-26 18:44 PT). The loop picker's next Ready card is 201 (migrate the sealed holdouts to avow and record a new baseline). Card 166 stays In Progress: its part 2 needs a fresh Codex model check, and Codex is at its usage limit until about 2026-11-28 11:55 local.

Owner ruling 2026-11-17 (answer to D281 part A): YES, convert the three already-unsealed holdout tasks H1 to H3; the still-sealed tasks must never be seen by author or reviewer seats.

Probe at 02:52:02Z (re-run with this session's CURSOR_AGENT variable unset; the session sets CURSOR_AGENT=1, which cursor_reply.py read as the agent path): agy, claude, cursor and grok ok; codex, copilot, muse at their limits; qwen gate busy (baccaratsim's heavy lock). kickoff_check.py passed on .mob/records/201/declaration.json, committed before this vote.

## Task force
- red: grok grok-4.6, writing in normal mode in a worktree.
- green: cursor composer-2.5.
- QA review: claude opus (claude-opus-5-5), the only Claude seat (quota conserved).
- sign-off: agy gemini-3.8-flash-medium, read-only.
No service holds more than two seats. dotnet runs are the facilitator's, under Avowry's heavy lock, queued behind baccaratsim's.

## Scope
1. The three unsealed copies (bench/holdouts-unsealed/H1-write.md, H2-modify.md, H3-write.md; gitignored, never tracked) are converted mechanically to the current language: the keyword phrase becomes avow, the .phrase extension becomes .avowry, and the code fence language becomes avowry. Only H2 holds old-language source (one start file); H1 and H3 hold none and keep their bytes. Each converted task builds with the current compiler through scripts/make-holdout-tasks.py (criterion 1).
2. bench/holdout-hashes.txt keeps the three D36 hashes as baseline 1 and gains the converted files' hashes as baseline 2, recorded before any run (criterion 2). The published results (docs/results/verdict-2026-10-28.md) and the private result history are marked baseline 1, never compared with baseline 2 rows.
3. scripts/check-no-holdout-in-tracked-files.py and the gate stay green; no holdout content is tracked (criterion 3).
No holdout run is started in this card.

## Vote
Yes adopts the card, the task force and the scope. A No says what would change it.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
