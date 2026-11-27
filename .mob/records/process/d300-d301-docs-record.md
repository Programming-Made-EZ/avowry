# D300, D301 and D298 (parts 5 and 6) docs record

Written 2026-11-27T22:37:52Z (from `date -u`) by the docs-writing seat (ctx-dw1). Applies the adopted D300, D301 and D298 parts 5 and 6 in place. Old and new text are abridged.

## Changes

### TWA66
- old: Prefer a different model family.
- new: Review requires a non-author in a different role, or a fresh context with a different perspective; model variety in review is an optional soft bonus, never mandatory, never a gate or coach check.

### TWA67
- old: no number is the goal, and a verdict is a judgment backed by data, not a stamp against a threshold.
- new: no number is the goal, and a verdict is a judgment backed by data, not a stamp against a threshold. Every mob decision should have evidence behind it: some analysis showing the change produced a real benefit, not just an assertion. The point is not to hit a ta ...

### TWA366
- old: Diversity of model matters, but diversity of roles matters more, because each role asks a different question of the work.
- new: Review independence comes from role diversity and a fresh perspective, because each role asks a different question of the work. Model variety in review is encouraged only as an optional soft bonus (the same instructions given to different models can yield diff ...

### TWA370
- old: **Work never stalls for lack of a specific model.** When a model is out of quota, its roles are reassigned to available models. In the extreme one model fills several roles, each in a fresh context with its own role charter and without the other roles' reasoni ...
- new: **Work never stalls for lack of a specific driver.** When a driver is out of quota, its roles are reassigned to available drivers. In the extreme one driver fills several roles, each in a fresh context with its own role charter and without the other roles' rea ...

### TWA371
- old: **Claude is a normal member of the rotation** (Sonnet by default, a stronger model only when the work needs it). It can fill roles, author, review and vote alongside Codex, Copilot, Grok and agy; in particular it takes seats while another model is out so that  ...
- new: **Every subscribed driver with quota is a normal member of the rotation.** Each can fill roles, author, review and vote; in particular a driver takes seats while another is out so that votes and reviews keep a full set of role perspectives. No driver carries e ...

### TWA372
- old: **How Claude is seated.** A seat is a fresh context given the role charter, the proposal and read access to the committed files, nothing from the facilitator's own reasoning. Where the headless CLI is signed in it is a driver like the others; otherwise the fac ...
- new: **How a seat is filled.** A seat is a fresh context given the role charter, the proposal and read access to the committed files, nothing from the facilitator's own reasoning. Where a driver's headless CLI is signed in it is seated as a driver; otherwise the fa ...

### TWA373
- old: Models rotate across the roles as much as availability allows; when the other models are out, a fresh Claude subagent per role is a legitimate seat.
- new: Drivers rotate across the roles as much as availability allows; when other drivers are out, a fresh context of the remaining available driver per role is a legitimate seat.

### TWA374
- old: - **Quota first, then Claude (product owner rule, 2026-10-29).** The team must not slip back into seating only Claude while other models still have quota. At every card start Codex, Copilot, Grok and agy are re-probed (no probe older than 60 minutes at card st ...
- new: - **Quota first (product owner rule, 2026-10-29).** The team must not slip back into seating one driver while others still have quota. At every card start every driver in the pool is re-probed (no probe older than 60 minutes at card start, with the probe evide ...

### TWA375
- old: Codex, or any non-Claude model with usable quota, is seated first in every role-seat it can take, each role in its own fresh context; one model filling every seat is acceptable when it is the only model with quota. Every Claude seat carries a recorded reason ( ...
- new: Every driver with usable quota is seated in the role-seats it can take, each role in its own fresh context; one driver filling every seat is acceptable when it is the only driver with quota. Every seat that skips an available driver carries a recorded reason ( ...

### TWA376
- old: the team checks that the Codex, Copilot, Grok and agy probes are under 60 minutes old
- new: the team checks that every driver's probe in the pool is under 60 minutes old

### TWA377
- old: - **Spread seats across the available drivers (product owner ruling, 2026-11-07; clarified the same day: no cap, Claude a full member).** Roles matter more than models, and the mob wants a mix of both. For votes, retros, gates and builds, lean on the non-Claud ...
- new: - **Model rotation exists solely to conserve cost (product owner proposals 2026-11-27 14:08 and 14:13 PT, D300; its own rule, separate from review; it replaces the spread-seats ruling of 2026-11-07).** Rotation spreads token usage across every subscribed drive ...

### TWA378
- old: one model may hold several roles on a card only in separate fresh contexts. A reviewer from a different model than the author is preferred; when no other model is available, a fresh context of the same model reviews, and the record says so.
- new: one driver may hold several roles on a card only in separate fresh contexts. A non-author in a different role, or a fresh context with a different perspective, satisfies review independence; a different model is an optional soft bonus when available, and its a ...

### TWA379
- old: - **Model diversity still matters, but never blocks.** Prefer spreading roles across different models when available. For Avowry's benchmarks the models are the customers and the test subjects, so which models were run is part of the evidence. Claude is a reas ...
- new: - **Model variety is an optional bonus and never blocks.** Where several models are available, using them in review adds perspective, but nothing requires it. For Avowry's benchmarks the models are the customers and the test subjects, so which models were run  ...

### TWA395
- old: - **Rotation order: Codex → Copilot → Grok → agy, with Claude a normal member (see Staffing: roles over models).** /   Claude is the sole driver only when every other driver is out; the log says why a seat went to whom.
- new: - **Cost rotation has no fixed named order (see Staffing: model rotation exists solely to conserve cost).** /   The live pool and probes decide who is available; one driver is the sole driver only when every other is out; the log says why a seat went to whom.

### TWA397
- old: Any of them can run dry from heavy use. /   Balance load across all four; do not hand-pick a favorite.
- new: Any of them can run dry from heavy use. /   Rotate across every subscribed driver with quota to spread token usage; do not hand-pick a favorite.

### TWA399
- old: - **The rotation unit is one TDD cycle** (Red, Green, commit, Refactor, commit, swap) by ONE driver. The /   incoming driver reviews the outgoing cycle first (run its tests, revert the fix to prove the red, check /   the refactor weakened nothing) and ends wit ...
- new: - **The cost-rotation unit is one TDD cycle** (Red, Green, commit, Refactor, commit, swap) by ONE driver. The /   swap does not decide who reviews: a non-author in a different role or fresh context reviews the cycle first (run its /   tests, revert the fix to  ...

### TWA449
- old: | Claude (last resort) |
- new: | Claude |

### STARTUP9
- old: Claude is an equal driver; grok and cursor-agent take at most one non-primary fallback seat each per card, only when no claude, agy, codex or qwen seat probes ok, with the reason in the seat log; every qwen seat is a heavy run (D289); agy reads through the fac ...
- new: every driver with quota is an equal member of the rotation. Seats with limited quota get at most one fallback seat each per card, never the primary writing seat, per the quota probe, with the reason logged. A seat marked as a heavy run takes and releases the h ...

### STARTUP4
- old: - Read the coach's latest.md and the open findings
- new: - Discussions check (D298): run one light GraphQL query (`gh api graphql`) for the repository's `hasDiscussionsEnabled`, its `discussionCategories` (the Decisions category must be present; it is Announcement format and maintainer-only) and the account's `viewe ...

### DEC6
- old: Two qwen roles never share one vote (one local model slot).
- new: Two seats that share one local slot never share one vote.

### DEC7
- old: - A qwen role is a heavy run (D289): the other mobs' heavy-*.lock files
- new: - A seat marked as a heavy run (D289) takes and releases the heavy lock: the other mobs' heavy-*.lock files

### DECNEW
- old: - The record is appended to its area file
- new: - The proposal says what outcome the change is expected to improve and how it will be observed afterwards; the retro that follows the change looks at that outcome and records the evidence, for or against, without a numeric target. Evidence: the proposal's expe ...

### DRIVERS
- old: (after title)
- new: Limited-quota services today: grok and cursor-agent (the standing cap in the agreement's staffing rule). The local model takes the heavy lock, and agy reads through committed bundles.

### DECIDERS
- old: A new record is appended to its area file and gets one entry in `areas.json`.
- new: A new record is appended to its area file and gets one entry in `areas.json`. Every adopted decision is posted to the Decisions category of GitHub Discussions (maintainer-only), titled "Decider DNNN: <title> (ADOPTED)", with plain words, the record, the votes  ...

## Line counts

TEAM_WORKING_AGREEMENT.md: 616 lines before, 616 after (`wc -l`). All edits replaced text within existing lines.

## Checks

- `python scripts/check-process-wiki.py`: process-wiki: OK (19 pages).
- `python scripts/check-decisions-index.py`: decision index: 292 records across 5 areas, passed.
- `python -m unittest discover -s tests -p test_live_docs_266.py`: Ran 17, 6 failures (same count as before). The messages concern HANDOFF.md unexpected hit lines, stale pins and the scan finding 7 hits instead of 9; none names a file or line this change touched.
- `python scripts/check-no-personal-names.py`: exit 0; its only listing is the archive section (board files), none in the edited files.

## Notes

- Helper script .mob/records/process/_apply_d300.py and its log _d300_log.json applied the edits; they can be removed (the seat may not delete).
- The coach brief outside the repository (COACH-BRIEF.md lines 37 and 38) needs the same change by its owner.
