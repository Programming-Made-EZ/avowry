# Plan: the six part (b) checks (owner ruling 2026-11-27 08:48 PT, Decider D291 step 2)

Drafted 2026-11-27T20:14Z (read from `date -u`). Six cards, 463 to 468, one per check; none merged (each can be tested apart). Every check lives inside phrase-lang (scripts/check-*.py or scripts/board, tests under tests/), and every card says in "Not in this card" that mob-defaults (`~/mob-crosscli`, `kickoff_check.py`) is not changed. All six pass `python scripts/check-story-persona.py`.

## Build order

| Order | Card | Check | Depends on | Reason |
|---|---|---|---|---|
| 1 | 462 (already on the board) | rerank.py places cards and reads the board without bodies | none | Not a new card. 465 and 468 depend on it (the light board read; `rerank.plan()` tolerating a ranked item with no Card number). It must therefore sit in the top block, ahead of them. |
| 2 | 463 | each retro follow-up is a #id or "none: reason" (check-retro-followups.py, done-retro.md line) | none | The first check in the ruling; it also sets the shared retro-section reader and the 2026-11-27 cutoff that 466 reuses. |
| 3 | 466 | the process pick names a D### with a counted tally (check-retro-pick.py) | 463 | Same retro file, same reader, same cutoff; cheapest right after 463. |
| 4 | 464 | pushed-retros gate (check-retro-pushed.py, reads refs/remotes/origin/main) | none | Needs git fixtures (a local bare origin) but no other card. Independent; placed after the two retro-text checks because the retro's content is complete before its push. |
| 5 | 467 | kickoff refuses unless a re-rank note follows the previous retro (check-rerank-note.py, git order) | none | Uses the same temp-repo fixtures 464 builds, so it is cheaper after it. |
| 6 | 465 | rank set when a card is created (new_card.py) | 462 | After 462, so `--after` can use the fixed `rerank.plan()`. |
| 7 | 468 | kickoff declaration records the picker output; check compares with the live board | 462 | Last: it is the largest and reads the board; it uses 462's light read and benefits from 465 (a new card always has a Rank, so the top 5 is never missing one). |

## Proposed Rank placement

Place 462, 463, 466, 464, 467, 465, 468, in that order, at the top of the Ready order, right before card 177 (rank 129), as the owner asked for these checks now. One reason to adjust the plain request: 462 is already on the board at rank 132, behind 177 (129), 446 and 447 (card 201's retro, re-rank section). 465 and 468 depend on it, and the picker skips a card whose dependencies are not Done, so the new block must not sit ahead of 462 with 462 left behind 177, 446 and 447 (it would be reached last of the four). Move 462 up with the block, as its first card (the command shape is `rerank.py --after <the card ranked just before 177> --cards 462,463,466,464,467,465,468`, applied only after a passed re-rank Decider and a committed record; this plan applies nothing).

## Things the facilitator should know before Ready

1. **Filing needs these cards after 462 is ranked.** The new cards have no Rank until `rerank.py` places them (card 465 fixes that for later cards); 462's own fix is what lets `rerank.py` run in one command.
2. **"Newer than the previous retro" (467) is read as git order,** not clock time: card 201's re-rank note was written (19:01:35Z) before the retro finished (inbox read 19:02:24Z), so a clock comparison would refuse the real flow. The card says a note committed in the retro's own commit or later passes. A Decider can overrule this reading before Ready.
3. **Checklist lines use `Evidence:`, not `Gate:`.** mob-defaults' `loop_checklists.py` accepts only its own registered gate scripts (`GATES`), and it cannot be changed. (`loop_checklists.py checklists` already prints findings against this repository's checklists today, so this is not a new failure; the cards avoid adding a new one.)
4. **mob-defaults already has `mob_process.py pushed-retros`,** but it reads card record JSON, not `docs/retros/*.md`; `checklists/done-retro.md` cites it for the retro metrics. 464 adds a separate phrase-lang check and leaves that one alone.
5. **The push hold.** While it stands, 464's check on the real newest retro reports "not pushed" (correct). The cards do not wire any check into the pre-commit or pre-push hook; the facilitator runs them at the retro and kickoff, next to `kickoff_check.py`. A later wiring card can follow if wanted.
6. **Cutoff.** 463, 464 and 466 check only retros dated 2026-11-27 or later ("written from now on"); card 201's retro passes all three form checks today (463 and 466); 464 passes only once it is pushed.
7. **New board rows to file:** each card needs a filed issue (new_card.py, one a minute as at card 201's retro) and its Depends on field set; 465's and 468's "Depends on: 462" and 466's "Depends on: 463" refer to issue numbers, which equal card numbers as at the last filing.
