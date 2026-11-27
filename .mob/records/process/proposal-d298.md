# D298: how adopted decisions are posted to GitHub Discussions (owner ruling 2026-11-27 13:41 PT)

Proposer: the facilitator, under the owner ruling of 2026-11-27 13:41 PT ("OK to the GitHub Discussions request you had on hold. Please go ahead and report back what you set up."; scope in the inbox entry) and the 08:49 and 10:02 PT rulings (the mob decides by Decider).

Facts read at 21:5xZ: Discussions are enabled on Programming-Made-EZ/avowry (private), the account's permission is ADMIN, and the categories are Announcements, General, Ideas, Polls, Q&A and Show and tell; there is no Decisions category, the API cannot create one, and this session has no browser for the web UI. The last decision posted is D256 (#437, in General), with the owner's title format and a body of plain words, the full record and the votes. Between D257 and D297, 39 decisions are adopted (D278 was rescinded and D285 has no record; neither is posted). Links are logged in .mob/records/discussions.tsv, which stops at D225. docs/decisions/INDEX.md is generated from areas.json by scripts/decision_files.py and checked byte for byte, so it can show links only through a code change.

## The proposal
1. Category: post in General, as D208 to D256 were, and flag to Timmy that the Decisions category is missing and needs the web UI; once it exists, new posts go there.
2. Plain words first: a fresh claude seat writes the plain-words part of each post into .mob/records/discussion-summaries.json (its existing format), committed before anything is posted, so the text is reviewable.
3. Posting: the adopted decisions D257 to D297 and this D298, oldest first, one post a minute, backing off on any rate-limit reply, titled "Decider DNNN: <title> (ADOPTED)". Each body stands on its own: the plain words, the full record copied from its area file, the vote summary copied from its decider-result.json where one exists, and an invitation for objections (an objection becomes a Decider proposal). No links to commits: every commit hash is written as code, so GitHub cannot link it; the owner's name is not written; no account path appears. Mob seats may comment.
4. Link record: every post's URL is appended to .mob/records/discussions.tsv and written as a "discussion" field in docs/decisions/areas.json; docs/decisions/INDEX.md shows it in a Discussion column, built test-first (red, green, refactor, a coach audit each) in scripts/decision_files.py before the links are written.
5. Rules: checklists/decider.md and docs/decisions/DECIDERS.md say every adopted decision is posted this way and its link recorded in both places before the decision's cycle closes.
6. Startup: docs/mob/STARTUP.md gains a Discussions check: one light GraphQL query shows Discussions enabled, the category present and a permission that can create a post (WRITE, MAINTAIN or ADMIN). If it fails, the decision files and INDEX.md stay the local record, the outage goes to Timmy in the inbox or report, and the missing posts are backfilled once the check passes.

## Vote
Yes adopts the six parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
