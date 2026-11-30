# D325: the owner proposal's part 2, outside-in from one red bar at the top

Proposer: the facilitator, on the product owner's 15:14 PT inbox entry of 2026-11-29 (part 3 amended 15:21 PT), relayed by the owner's assistant; full text in mob-defaults' TEAM_WORKING_AGREEMENT.md, section "Outside-in structure and mob involvement", on main at 34e0d5f. Classed under D299 as a proposal, voted by part as the entry allows, because the three parts fit Avowry's agreement differently.

## Fit with the agreement

The agreement already holds most of part 2: D137 (Outside-in TDD with ZOMBIES) starts from a failing acceptance test for one criterion, builds each layer with unit-level TDD and test doubles, and keeps the acceptance test failing until the last unit is built. Two things are missing: the nesting of the driver-navigator loop inside TDD and of acceptance criteria inside feature and epic, each reporting up; and the rule that there is one red bar at the top that is not green until every layer underneath is solid.

## The proposal

1. The D137 bullet gains one sentence: the loops nest (driver-navigator inside unit TDD, inside the acceptance criterion, inside the feature, inside the epic), each reporting up, and there is one red bar at the top: a feature or epic is not green until every story and criterion under it is green.
2. Nothing else changes in how a card's red and green steps run.

Expected outcome (D301): the next card's retro feedback-loop lens (D165) reports each nested loop by name, and no feature is marked done while a story under it is open; checked at the next two retros.

## Vote

Yes adopts this part as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
