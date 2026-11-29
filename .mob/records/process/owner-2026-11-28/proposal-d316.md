# D316: corrective checklists from the coach, with evidence-based proof, codified (owner direction, 2026-11-28)

Proposer: the facilitator, on the inbox entry of 2026-11-28 12:12 PT (OWNER DIRECTION, the product owner, relayed by the owner's assistant via Dispatch) and its addendum of about 12:20 PT. Classed under D299 as an owner direction: this vote adopts the wording and where it lives. The coach brief already has a matching [corrective-checklist] section. The coach's checklists CC-001 and CC-002 are already being worked under it.

Expected outcome (D301): every process violation the coach finds is cleared through committed evidence at the next loops, and none is cleared by a statement alone; observed in the coach's reports (each checklist's open and clear times) and the step commits that work them.

## The proposal

Append this subsection to section 3 of TEAM_WORKING_AGREEMENT.md, after "Independent coach, stopping the line, cycle-start probes and root causes":

### Corrective checklists from the coach, with evidence-based proof (owner direction, the product owner, 2026-11-28; D316)

The product owner directed this on 2026-11-28 (call about 12:10 PT, addendum about 12:20 PT, relayed by the owner's assistant through Dispatch): when the mob is not following its own guidelines or this agreement, the coach opens a corrective checklist, and the mob works through it at every feedback loop until the coach clears it.

- **What opens one.** Any CI/CD violation (for example commits left unpushed under the push rule), any breach of this agreement, or any other process failure the coach finds. The coach opens it in its report and in the inbox as a COACH FINDING, with an id (CC-001, CC-002, ...).
- **What each checklist names.** The violation; the evidence; the items to check at each loop; the owner (the role that works it); and what clears it.
- **Where it is worked.** At every feedback loop of the dev cycle: card kickoff, each red, green and refactor step and driver rotation, review and sign-off, CI result, pre-push, and the retro. At each loop the facilitator works every open checklist before starting the loop's own step, and records the result in that step's commit.
- **Evidence, not statements.** Every check on a corrective checklist has an evidence-based test that proves it was done: an output the coach or an automated check can inspect (a log line, CI output, a file that exists, a commit record, a committed row). A sentence saying the check was done is not evidence.
- **Clearing.** Only the coach clears a checklist, after its re-check finds the evidence for every item; the owner may waive one in writing. A checklist that is still open at the retro is raised there.

## Vote

Yes adopts the wording and its place. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
