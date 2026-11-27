# D287: write the 2026-11-26 owner rulings into TEAM_WORKING_AGREEMENT.md and a facilitator cycle-start checklist

Proposer: the facilitator, 2026-11-27 time not recorded; committed 04:16:50Z, while the line is stopped on five open coach findings (process work only; no card cycle, push, Done or kickoff).

The product owner ruled, on 2026-11-26 (all acknowledged in the inbox at 03:47Z and 04:05Z on 2026-11-27):
- 19:26 PT: an independent, read-only agile coach (avowry-coach), triggered by every work cycle through a line the facilitator appends to cycles.jsonl; a coach FINDING (FAIL) stops the line until the coach resolves it or the owner waives it.
- 19:26 PT: kickoff_check refuses on any OPEN owner ruling; the pre-train and pre-push gates refuse on any open coach FAIL or OPEN COACH FINDING; each refusal built test-first, also in mob-defaults.
- 19:27 PT: write the coach into TEAM_WORKING_AGREEMENT.md as a process amendment through the normal flow.
- 19:55 PT: probe every AI seat for quota at every cycle start; skip and log a seat that is not ok; no seat is used without a fresh ok probe.
- 19:58 PT: when something cannot be done, find the root cause, try a fix, and report it; stop or pause only on the owner's word or OK, on an open coach FAIL, or by skipping an out-of-quota seat.

## The change
1. TEAM_WORKING_AGREEMENT.md gains one section in "3. Practices", before the experimental section: "Independent coach, stopping the line, cycle-start probes and root causes (owner rulings 2026-11-26, D287)". It states the coach's role and read-only seat (exempt from one session per repository), the work-cycle trigger and the cycles.jsonl line (ts, cycle_id, card, step, sha, driver) with the wake rule, the checks the coach makes, its outputs (findings.json with its fields and a dated report), that a coach FAIL stops the line (resolved only by the coach or an owner waiver), the kickoff, pre-train and pre-push refusals (to be built test-first; applied by hand until then), the cycle-start probe rule, the root-cause-not-stop rule, the inbox read at every boundary and before every seat launch, that the work-cycle trigger replaces the 30-minute timers for Avowry, and that the text is re-aligned with the mob-defaults coach section when it lands (none at origin 544bdfc).
2. A new process-wiki page docs/process-wiki/rules/cycle-start.md, the facilitator's cycle-start checklist, in seven steps: read the inbox and apply open rulings (stop on an open coach finding); read the coach's latest.md and findings.json; probe every seat afresh (CURSOR_AGENT unset for cursor-agent); staff to the rulings (Claude an equal driver; grok and cursor-agent at most one non-primary seat each per card, only as a fallback, reason logged); heavy runs behind other mobs' locks; root cause not stop; append the cycle line and wake the coach. One row in docs/process-wiki/INDEX.md.
These are standing owner rulings; the vote is on the wording and its placement, not on whether to adopt them.

## Vote
Yes adopts the section and the checklist as described. A No names the wording or placement it would change.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
