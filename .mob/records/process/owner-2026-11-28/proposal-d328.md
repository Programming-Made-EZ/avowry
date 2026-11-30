# D328 (amended D324): the owner proposal's part 1, an epic, feature and story hierarchy on the board

Proposer: the facilitator, on the product owner's 15:14 PT inbox entry of 2026-11-29 (part 3 amended 15:21 PT), relayed by the owner's assistant; full text in mob-defaults' TEAM_WORKING_AGREEMENT.md, section "Outside-in structure and mob involvement", on main at 34e0d5f. Classed under D299 as a proposal, voted by part as the entry allows, because the three parts fit Avowry's agreement differently.

Amended after D324 (3 Yes, 2 No): the test author's No (grok) asked that epic and feature trackers be a third card shape that lists its children, takes no Rank and is never pulled as work in progress; the QA's No (muse) asked that clause 2 cover Story cards only, with Contract and bug cards inheriting the Feature and Epic of the Story they enable. Both are made below; nothing else changes.

## Fit with the agreement

Avowry's cards are user stories with ZOMBIES acceptance criteria (Connextra story, at most three criteria, TEAM_WORKING_AGREEMENT.md Board and cards) and bugs; each card names a Milestone (a purpose). Epic and feature appear only as loop names in the retro's feedback-loop lens (D165). There is no feature layer and no epic record.

## The proposal

1. The agreement's Board and cards section takes the hierarchy as written: an epic is one particular user doing one big thing across a series of user journeys; a feature is the bundle of user stories for one user journey inside an epic; each user story sits under one feature and carries ZOMBIES acceptance criteria.
2. Every new Story card names its Feature and its Epic in two new card fields; a Contract card or a bug card inherits the Feature and Epic of the Story it enables and does not name its own. An epic and a feature are each a tracking issue of a third card shape (Tracker) on the Phrase Board: it lists its children, takes no Rank and is never pulled as work in progress. Existing cards are not rewritten; each gets its fields when it is next refined or kicked off.
3. A card is filed to add the two fields to the card template, scripts/board/new_card.py and the card checks, test-first, ranked after #542.

Expected outcome (D301): within the next five cards filed, every new Story card names a feature and an epic that exist on the board as Tracker issues, and no Tracker is ranked or pulled; measured by the card check on the board files.

## Vote

Yes adopts this part as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
