# Card 556 slice

- Scope window: scripts/mob_process.py, check_records' order rule (previous_record and the "predates" line) and the trail record's key check (the required set gains one optional key, "interrupts"); tests in a new tests/test_mob_process_556.py. Nothing else in the check changes.
- Contract table (D312 (a)):
  - previous_record(card, record_commits, commit_order): today the record committed just before this card's; with "interrupts": M, the record committed just before card M's record.
  - the key check: today exactly {schema, card, title, process, seats, retro, notes}; after, those plus an optional "interrupts" (an integer).
  - value types for "interrupts": an integer naming a card with a committed record (accepted); a card with no record (refused); a card whose kickoff record (task-force.md's first commit) is later than the interrupting card's issue creation (refused); a non-integer (refused as a malformed record); absent (today's rule).
- Criteria, one per cycle, cap 1 cycle each (3 in all, D175): 1 an interrupting card passes (card 551's draft trail with "interrupts": 536); 2 without the field today's rule and its exact line hold, and every existing order-rule test passes unchanged; 3 a false "interrupts" is refused with the exact line.
- Hostile inputs: "interrupts" naming the card itself; naming a card later than itself; a string value.
- Each cycle runs as a D329 trial step (RED, fix, Blue), four seats each, Live-review trailers.
