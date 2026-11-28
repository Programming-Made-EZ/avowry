# D315: push on commit, default-off feature flags and topic routing, codified (owner rule, 2026-11-28)

Proposer: the facilitator, on the inbox entry of 2026-11-28 12:25 PT (OWNER DIRECTION, the product owner, relayed by the owner's assistant via Dispatch) and its line "PUSH RULE CONFIRMED 2026-11-28 13:15 PT" with the product owner's own words. Classed under D299: The product owner stated it as a rule, so this vote does not decide whether the rule holds; it adopts the wording and where it lives. Dispatch approved the plan at 15:52 PT.

Expected outcome (D301): every commit reaches origin within one push cycle of being written; no user-facing change reaches origin without a default-off flag; requests outside the mob's topics are passed back with their owner named. Observed in the push log (each commit's push time) and the coach's audits.

## The proposal

Append this subsection to section 3 of TEAM_WORKING_AGREEMENT.md, after "CI on main is part of the line":

### Push on commit, default-off feature flags and topic routing (standing rule, the product owner, 2026-11-28; D315)

The product owner stated this as a rule on 2026-11-28 (call about 12:20 PT, relayed by the owner's assistant through Dispatch) and confirmed the push in their own words at 13:15 PT: "Yes, the Avowry mob should push every commit to GitHub right after writing it, from now on, with no further check-in from me."

- **Push on commit.** Every local commit is pushed to origin right after it is written, through the normal pre-push hook. Never `--no-verify`, never a force-push, never a rewrite of pushed history. One push runs at a time; commits written while a push runs go out with the next push. After each push, the CI rule above applies (`python scripts/check-ci-main.py --wait 1500`).
- **Default-off flags before the push.** Any commit that affects users in any way sits behind a feature flag that defaults to OFF before it is pushed, registered as the feature-flag policy (D136, `docs/FLAGS.md`) says. A commit that changes only the mob's own records, process documents or tests needs no flag.
- **Topic routing.** Requests are classified by topic and routed to the owning bot: trip itinerary, bookings and logistics to Travel Planner; expenses, receipts and LGS chargeability to Accountant; code, CI/CD, checklists and mob working agreements to the relevant mob; scheduling and research to the owner's assistant. A request that spans topics is split across its owners. A request that reaches the mob outside its topics is passed back to Dispatch with its owner named, not worked.
- **Known cost.** Until card #445 speeds up `scripts/mob_process.py check`, the pre-push hook takes about 19 minutes (1115 s on 2026-11-28), so pushes run in the background over SSH with keepalives and the loop does not wait on them.

## Vote

Yes adopts the wording and its place. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
