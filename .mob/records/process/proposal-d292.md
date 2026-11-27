# D292: how agy seats read the repository

Proposer: the facilitator, on Dispatch's instruction (wake-facilitator-2026-11-27-0848-0849.txt) and under the 08:49 PT owner ruling (permission scoping is a process question the mob settles by Decider).

Background: on card 201 the facilitator's run of agy with --dangerously-skip-permissions was blocked by the Claude Code permission check, and that flag is not an option. Without it, agy's headless plan mode auto-denies its command permission, so it cannot read the repository itself. Both agy seats on card 201 therefore read text the facilitator gave them: the sign-off read one bundle file (committed as a manifest with each file's git blob and SHA-256, and the bundle rebuilt from the blobs matched), and the fix review read the diffs in its prompt. The coach accepted both once the manifest was committed (AC-019).

Only two options are allowed: (A) a narrowly scoped read-only allow rule in agy's own settings, or (B) agy keeps reading through the facilitator.

## The proposal
Option (B): agy seats keep reading through the facilitator. For every agy seat the facilitator gives it a bundle file or the diffs in its prompt, commits a manifest of the bundle (each source path, tree, git blob and SHA-256, plus the bundle's SHA-256), and the seat's record says which statements came from the facilitator's records. No permission setting of agy, Claude Code or any other tool is changed.

Why (B): it changes no safety setting on the owner's machine, it already worked on card 201 and passed the coach, and the manifest makes every agy input checkable. Its cost is that agy cannot look beyond what the facilitator gives it; a reviewer seat that must explore the repository is staffed with a service that can read it (claude) instead. Option (A) is reconsidered only if a later retro shows that cost blocking real work.

## Vote
Yes adopts option (B) as described. A No names the one condition it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
