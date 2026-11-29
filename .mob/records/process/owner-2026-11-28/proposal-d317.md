# D317: the process backlog audited against the retro-hypothesis frame, and standalone process lists retired (owner request and proposal, 2026-11-28)

Proposer: the facilitator, on the inbox entry of 2026-11-28 12:31 PT (OWNER REQUEST, the product owner, relayed by the owner's assistant via Dispatch). Classed under D299: the audit is an owner request (it is done, and this vote adopts its result); the retirement of standalone lists is a proposal (the owner said "ideally"), which this vote decides.

The audit: a read-only inventory of every process and behavioural improvement item, wherever the mob keeps them, fitted to the retro-hypothesis frame (behaviour, hypothesized impact, metric, check): .mob/records/process/owner-2026-11-28/audit-d317.md (225 rows, I01 to I225; 185 unique items, 40 rows being board twins of experiments.md entries). Its sources: the TWA experimental section (36 rows), docs/experiments E1 to E5 (5), docs/retros/experiments.md (96), the inbox's OPEN entries (7), process and tooling cards on the boards (81).

Expected outcome (D301): every process item the mob keeps states its behaviour, hypothesized impact, metric and check, and no new process item is kept outside a retro hypothesis; observed at the next retros (each new process item has all four parts) and in the coach's audits (no new entry in a retired list).

## The proposal

1. The audit record is adopted as the result of the owner's request: 40 items fit the frame as written and are kept; 61 are kept in the rewritten form the record gives (a one-line hypothesis, metric and check each); 84 are dropped from the process lists (tooling defects stay bug cards, items already adopted into the TWA or enforced by a script are recorded as done, twins and superseded items are removed). Calls on board cards were made from titles; each card's body is read before it is closed.
2. Standalone lists are retired, as the owner proposed: docs/retros/experiments.md and docs/experiments/ (E1 to E5) are frozen with a header line saying "Retired by D317 (2026-11-28): no new items; every surviving item is in .mob/records/process/owner-2026-11-28/audit-d317.md, and new process items enter only as a retro hypothesis." Nothing is deleted. The TWA experimental section stays: it is the destination form of the frame (each entry a hypothesis with a metric and the Decider that adopted it).
3. From now on a process item exists only inside a retro hypothesis: a retro's process pick (D310's checker holds its Decider and tally) states the behaviour, the hypothesized impact, the metric and the check, and the TWA experimental section records it when adopted.
4. Follow-up card: close the board's process cards that the audit dropped or folded (about 60 Mob Board Todo cards, including the 40 twins), each after reading its body, with a closing comment naming D317 and the audit row; filed with new_card.py and placed by rerank.py after card 530.

The audit record itself is committed beside this proposal (audit-d317.md); its totals: fits 40, rewrite 61, drop 84 unique items (fits 40, rewrite 80, drop 105 raw rows).

## Vote

Yes adopts the four parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
