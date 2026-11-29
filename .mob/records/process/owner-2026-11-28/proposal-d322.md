# D322 (amended D321): every seat goes to the least-recently-used model whose fresh probe is OK, checked before launch, with overrides recorded

Proposer: the facilitator, on the product owner's 02:45 PT inbox entry of 2026-11-29 (relayed by the owner's assistant): "rotation exists only to spread token usage evenly, so seat selection should give each seat to the least-recently-used model that has quota. Fix the root cause in how seats are selected, not case by case." Classed under D299 as an owner direction (the rule) with asks for the Decider (how it is applied).

Amended after D321 (4 Yes, 1 No): the test author's No (grok) asked that the expected outcome use part 1's per-seat eligibility, since a write seat may reuse a writer before a read-only service is seated, and a window with more seats than eligible services seats some twice. That change is made below, and nothing else changes except the counting note the coach asked for. Voted with fresh seats picked by the same picker.

## Ask 1: why selection drifts (the facilitator's finding)

The owner's guess is right, with one correction. A rule exists: D164's least-recently-used check, `claude_wait_problem` in mob_process.py (mob-crosscli), which refuses a Claude seat while an available model has waited longer. But:

- it runs only inside the facilitator.py runner and decider.py; every seat the facilitator launches by hand (seat_log.py launch, then the agent tool) never calls it (seat_log.py has no reference to it), so the model is chosen by the facilitator's own judgment and only written down in declared_model and declared_reason;
- it guards Claude seats only, so a non-Claude model can be over-used with no check: since 2026-11-28, agy 101 launches, claude 60, qwen 19, and no other model; card 536 has had 12 Claude seats and 2 agy; last launches: copilot 2026-11-07, codex 2026-11-14, muse 2026-11-16, grok and cursor 2026-11-27 (.mob/records/seat-use.jsonl);
- the Decider's vote scripts fix the voters as agy for four roles and qwen for one.

## The proposal

1. The rule (TEAM_WORKING_AGREEMENT.md, in the seat-selection section): every seat, of any role and including Decider voters, goes to the service least recently launched in .mob/records/seat-use.jsonl among the services whose probe, taken for that seat after the coach's verdict, is OK and which can do the seat's work (a write seat needs a service the safety rules let write; codex stays out of write seats until card 305 is done). Ties go to the service with the fewest launches. Any other choice is an override: the launch row's declared_reason starts with "override:" and one line saying why. The coach checks each launch against the probe and the history.
2. Until the enforcing card is Done, the facilitator runs a picker script before every launch (it reads the seat's probe and seat-use.jsonl, prints the least-recently-used eligible service and the ordering) and quotes its line in the launch row; the picker script and its output are committed with the launch.
3. File a card, ranked directly after #536 and before #465: seat_log.py launch refuses a seat whose service is not the least-recently-used eligible one unless the reason starts with "override:", using the same ordering as the picker (D164's check made general), with tests. The Decider vote scripts pick voters by the same ordering.
4. Codex: it takes review and voting seats now (read-only); card 305 (the delete scan for codex commands, now Draft) is refined into the card template and ranked after the card in part 3, so codex can take build seats.
5. Copilot (out of quota), cursor (needs a login on the owner's machine) and muse (out of quota until 2026-11-30 00:00Z) rejoin automatically when a probe passes; nothing is changed for them.
6. Report the change and the new seat distribution in the entry's MOVED line, and again in card 536's retro.

Expected outcome (D301): over the next 20 seat launches after this decision, each launch goes to the service the picker names for that seat, that is the least recently launched among the services eligible for that seat (probe OK at launch time and able to do the seat's work), except recorded overrides; so a read-only service (codex) is never counted as skipped by a write seat, and when a window holds more seats than eligible services, a service is seated twice only after every eligible service has been seated once. The coach's audit of each launch finds the seated service equals the picker's line for that seat; measured in seat-use.jsonl and the probe files.

Counting (the coach's note on D321): the picker counts every launch row in seat-use.jsonl, old-format rows without a work type included, so its counts (for example codex 221) differ from a count of new-format rows only; the ordering uses the last launch time, which both agree on.

## Vote

Yes adopts the six parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
