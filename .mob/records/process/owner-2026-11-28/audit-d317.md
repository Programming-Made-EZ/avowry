# Avowry process inventory against the retro-hypothesis frame

Read-only inventory, first-pass fit only. Nothing here is decided; the Decider decides. Repository: ~/projects/phrase-lang. Date of reading: 2026-11-28.

Frame: the team raises a behavioural suggestion in a retro and states (a) the behaviour, (b) a hypothesized impact, (c) a metric, (d) a check or test that proves the behaviour did what was expected.
Codes in the a-d columns: Y = stated, P = partly or implied, N = absent. Calls: fits, rewrite (with the proposal in the summary or in a group rule), drop-candidate (with the reason).

## Method and limits

- Section 1 (TWA experimental section) read in full: lines 487 to 597 of TEAM_WORKING_AGREEMENT.md; line numbers below are file lines.
- Search of docs/ and .mob/ and MOB.md for "parked", "process idea", "process backlog": no file matched. "Backlog" matches only decision records, ADRs and old retros (no process list). The process backlog file is docs/retros/experiments.md (its own header says "Retro experiments (D183 retro log)").
- Inbox: only entries under "## OPEN" are counted (lines 14 to 50 of ~/.mob-inbox/avowry.md). Three entries labelled PROPOSAL sit under "## ACKNOWLEDGED" (idle after green records, idle after Done, async hand-back stall); they are routed to Deciders D307 and D308 and are not counted. The owner's own audit request (12:31 PT) is this task and is not counted as an item; its addendum PROPOSAL is counted (I139).
- Board: `gh issue list` returns 175 open issues and no board status. Board status was read from the two GitHub Projects (read only): Phrase Board (project 1) carries Ready or In Progress; Mob Board (project 2) carries the process cards as "Todo" (not Ready). Process or tooling cards were kept; product language, compiler, benchmark, holdout and docs-for-users cards were left out (for example 450 to 459, 442, 302, 304, 177, 163 to 166, 344 to 349). Mob Board also lists cards numbered 1 to 69 that are not Avowry issues (a different repository's items such as "default template ... "); they are out of scope and not counted.
- Many board cards have a twin: the same title is also an RX entry in docs/retros/experiments.md (moved there at re-rank 21, D185, yet the cards were never closed). Twins are listed in both places and flagged, so "items" has a raw count and a unique count.
- Calls on cards are first-pass guesses from titles and headers; I did not read card bodies. "Verify" means the owner or the mob should read the card before deciding.

## Group rules used for card calls (to keep rows short)

- G-bug: a tooling or driver defect with no behavioural suggestion in it. It stays a bug card on the board; it is not a process item, so drop-candidate from the process list.
- G-check: a script or test card that is really the check (d) of a named behaviour. Rewrite: fold into that behaviour's hypothesis as its check, and close the card as a standalone item.
- G-loop: unattended loop runner cards. Hypothesis: the loop runs cards without human nudges. Metric: Dispatch nudges per card and idle minutes per card (the two lines already committed in each retro, I11). Check: the loop run record plus a planted-failure test of the runner.
- G-decider: Decider mechanics. Hypothesis: fewer lost or re-asked rounds. Metric: median minutes per vote window and voteless attempts per window (already in I06 and I10). Check: the runner's own test with a planted failing window.

---

## Source 1: TEAM_WORKING_AGREEMENT.md, "Experimental values, principles and practices" (lines 487 to 597)

36 entries. Each already states a hypothesis (Hypothesis line), a metric, a trial length and a Decider id. Weak point common to most: (d) is "counted from git or the retro" with no committed check; a few name a tooling card "filed with this pick".

| id | where | summary | a | b | c | d | call |
|---|---|---|---|---|---|---|---|
| I01 | TWA 491 | Land or discard: each task ends LANDED or DISCARDED (D22, 2026-10-26, 3 cards) | Y | Y | Y | P | fits (trial length passed; needs its keep/drop Decider) |
| I02 | TWA 498 | Pre-ship gate trial G1-G3 (D193, 3 mob-crosscli cards, third pending) | Y | Y | Y | Y | fits |
| I03 | TWA 501 | Three Amigos refinement before the red seat (D150) | Y | Y | Y | Y | fits |
| I04 | TWA 504 | Persona demo after Done (D150) | Y | Y | Y | Y | fits |
| I05 | TWA 507 | Claim equals commit plus pre-ship evidence gate (D154) | Y | Y | Y | Y | fits (already checked by mob_process.py record check) |
| I06 | TWA 510 | Decision-seat breaker (D178) | Y | Y | Y | P | rewrite: add check "decider tally script counts empty or voteless attempts per window from window records, target 0" |
| I07 | TWA 513 | Stale probe, no seat start (D188; F-085) | Y | Y | Y | Y | fits (enforced by the in-flight command; metric counts overrides) |
| I08 | TWA 516 | A gate says SHIP only on commands it ran or named (D190) | Y | Y | Y | Y | fits |
| I09 | TWA 519 | Gate reports state their environment (D176) | Y | Y | Y | P | fits |
| I10 | TWA 522 | Parallel voter dispatch plus preflight (D174, tuned D228) | Y | Y | Y | P | rewrite: split into two hypotheses (parallel dispatch; preflight) each with its own metric and check |
| I11 | TWA 525 | No idle between steps; idle minutes and Dispatch nudges per card (D230) | Y | Y | Y | Y | fits |
| I12 | TWA 528 | Task-force declaration carries the standing evidence block (D234) | Y | Y | Y | P | fits |
| I13 | TWA 531 | Seat plans follow a live probe; a misbehaving driver is repaired (D236) | Y | Y | Y | Y | fits (check_seat_plan.py named; not in repo yet) |
| I14 | TWA 534 | Prompts to an external driver checked for the local account name (D240) | Y | Y | Y | Y | fits (prompt-checks.jsonl; tooling card named) |
| I15 | TWA 537 | A writing seat keeps each file's line endings (D242) | Y | Y | Y | Y | fits |
| I16 | TWA 540 | A merge is verified before a gate starts (D243) | Y | Y | Y | Y | fits |
| I17 | TWA 543 | A seat-start change carries a live start-proof (D245) | Y | Y | Y | Y | fits |
| I18 | TWA 546 | Wall-clock tests run alone in an isolated collection (D247, rewritten D254) | Y | Y | Y | Y | fits (guard test WallClockTestsRunIsolated already enforces the rule; trial asks whether failures stop) |
| I19 | TWA 548 | The slice names the guard tests that scan any new kind of tracked file (D249) | Y | Y | Y | Y | fits |
| I20 | TWA 550 | A gate records the toolchain version before and after (D251) | Y | Y | Y | Y | fits (scripts/gate_stamp.py not on disk yet) |
| I21 | TWA 552 | Differential check of old against new for text-rewriting functions (D256) | Y | Y | Y | Y | fits |
| I22 | TWA 554 | A push is reported only after its result is read unpiped and remote head equals local (D260) | Y | Y | Y | P | fits |
| I23 | TWA 556 | Slice size cap 15360 bytes (D168) | Y | Y | P | P | rewrite: metric "review findings per card" has no target; add target and a size check in scripts/check-slice-tests.py instead of reviewer re-measure |
| I24 | TWA 559 | Hostile-input list in the slice (D167) | Y | Y | Y | P | fits |
| I25 | TWA 562 | Assumption line in the slice (D166) | Y | Y | Y | P | fits |
| I26 | TWA 565 | Facilitator pre-window checklist (D158) | Y | Y | Y | Y | drop-candidate: now the permanent cycle-start checklist (docs/process-wiki/rules/cycle-start.md, TWA line 485) and corrective checklists (I142); verify no extra content |
| I27 | TWA 568 | One acceptance criterion per red-green cycle (D157) | Y | Y | Y | Y | fits |
| I28 | TWA 571 | Mechanical rewrites carry a byte-parity check (D202) | Y | Y | Y | Y | fits |
| I29 | TWA 574 | Gate and sign-off runs isolated, with a Load line (D202) | Y | Y | Y | P | fits |
| I30 | TWA 577 | Red before the atomic green (D204) | Y | Y | Y | Y | fits |
| I31 | TWA 580 | Guard tests read committed blobs (D206) | Y | Y | Y | P | fits |
| I32 | TWA 583 | Cold-reader seat and story-promise check for docs cards (D206) | Y | Y | Y | P | fits |
| I33 | TWA 586 | Docs-card gate review starts on the final tip (D219, D226) | Y | Y | Y | Y | fits |
| I34 | TWA 589 | A Ready table row naming two constructs becomes two ids (D222) | Y | Y | Y | Y | fits |
| I35 | TWA 592 | Stop a waiting seat before its runs are taken over (D267) | Y | Y | Y | P | fits |
| I36 | TWA 595 | A green brief names the caller of every new helper; first gate in CI checkout shape (D270) | Y | Y | Y | P | fits |

## Source 2a: docs/experiments/ (five standalone experiment files)

Each already has Hypothesis, Metric, Trial scope and a retro Decider. They are the closest thing to the frame, but live in their own folder, apart from the TWA section.

| id | where | summary | a | b | c | d | call |
|---|---|---|---|---|---|---|---|
| I37 | docs/experiments/E1-true-mobbing.md | True mobbing (driver and navigator); paused D8, retro D12 kept it open and opt-in, nothing written into the TWA | Y | Y | Y | P | drop-candidate: D12 left it opt-in with no TWA text; reopen only as a new hypothesis with a baseline (its own bootstrap note) |
| I38 | docs/experiments/E2-live-dashboard.md | Live mob dashboard to cut time to notice a stalled handoff | Y | Y | Y | P | rewrite: metric "minutes a stalled seat goes unnoticed" (idle lines of I11 now give it); check: stall-detection test in status.json |
| I39 | docs/experiments/E3-decisions-by-area.md | Decision log split by area to cut tokens read per seat | Y | Y | Y | P | fits (area files exist, docs/decisions/); record its keep/drop Decider |
| I40 | docs/experiments/E4-coding-guidelines.md | Coding guidelines plus review checklist; recurring-class findings per card, 10 cards | Y | Y | Y | P | fits (record its keep/drop Decider; docs/CODING_GUIDELINES.md exists) |
| I41 | docs/experiments/E5-linux-check-before-push.md | A Linux check before push to cut Linux-only reds on main | Y | Y | Y | P | fits (open: step 1 feasibility; hook already takes 28 minutes, see I138) |

## Source 2b: docs/retros/experiments.md (538 lines; the standalone process backlog)

Header rule: "Process improvements are not board cards ... A retro may drop an entry with a reason." Items by section. Entries of the "RX" kind carry Owner, Proof, Trigger key, Source and Status (all "open"); none states a hypothesis, and the proof is "measure X on the next story" at best. First pass for the RX entries: a=Y b=N c=P d=P unless noted.

| id | where | summary | a | b | c | d | call |
|---|---|---|---|---|---|---|---|
| I42 | experiments.md 9 | F-008 corrective owner: audit lens owns the FLAG until .mob/findings.json exists | Y | N | N | N | drop-candidate: superseded by coach findings (findings.json, AC rows) and corrective checklists (I142) |
| I43 | experiments.md 19 (RX-220) | Loop runner starts a corrective card while a finding blocks | Y | N | P | P | rewrite (G-loop) |
| I44 | experiments.md 27 (RX-221) | Loop runs a card in the repository its line names | Y | N | N | P | rewrite (G-loop) |
| I45 | experiments.md 35 (RX-222) | Loop wires retro and re-rank steps and stops when one fails | Y | N | N | P | rewrite (G-loop) |
| I46 | experiments.md 43 (RX-223) | Loop takes the per-card retro from every role | Y | N | N | P | rewrite (G-loop) |
| I47 | experiments.md 51 (RX-224) | Loop re-ranks Ready through the PM and a Decider | Y | N | N | P | rewrite (G-loop) |
| I48 | experiments.md 59 (RX-062) | Atomic runs: fresh worktree, landed or discarded | Y | N | P | P | drop-candidate: same behaviour as I01 (D22) |
| I49 | experiments.md 67 (RX-065) | Loop runs one card with a pinned toolchain | Y | N | N | P | drop-candidate: covered by the toolchain stamp, I20 (D251) |
| I50 | experiments.md 75 (RX-068) | Loop liveness, publish, STOP file, Needs-product-owner file | Y | N | N | P | drop-candidate: the inbox channel, Dispatch watchdog and I11 now do this; verify |
| I51 | experiments.md 83 (RX-070) | Loop runs every card atomically | Y | N | P | P | drop-candidate: duplicate of I48 and I01 |
| I52 | experiments.md 93 (RX-066) | Loop: bounded retry, park and split on failure | Y | N | N | P | rewrite (G-loop; metric retries per task as in I01) |
| I53 | experiments.md 103 (RX-269) | mob_process.py keeps LF line endings | Y | N | P | P | drop-candidate: superseded by I15 (D242, keep each file's endings) |
| I54 | experiments.md 111 (RX-272) | facilitator.py and test_card_mode.py keep line endings | Y | N | P | P | drop-candidate: superseded by I15 |
| I55 | experiments.md 119 (RX-287) | locate_muse takes one kind of root | P | N | N | N | drop-candidate (G-bug) |
| I56 | experiments.md 127 (RX-255) | Delete scan covers the residual forms and path forms | Y | N | P | P | rewrite (G-check: check of the no-recursive-delete rule; scripts/check-unsafe-deletes.py and delete_guard.py exist) |
| I57 | experiments.md 135 (RX-271) | Loop and audit thresholds are parameters | P | N | N | N | rewrite (G-loop) |
| I58 | experiments.md 143 (RX-273) | Each gate has a red run proving its test catches a broken gate | Y | N | P | P | rewrite: hypothesis "a gate with a watched red catches planted breakage"; metric gates without planted-fail run; check: planted-fail fixture (overlaps I30) |
| I59 | experiments.md 153 (RX-280) | Muse usage text reads as signed in | P | N | N | N | drop-candidate (G-bug) |
| I60 | experiments.md 161 (RX-285) | Muse's sandboxed shell completes a command | P | N | N | N | drop-candidate (G-bug; driver repair covered by I13) |
| I61 | experiments.md 171 (RX-236) | Process wiki closes the writer's seven content gaps | Y | N | N | P | rewrite (check-process-wiki.py and check-wiki-trial.py exist: hypothesis "a seat reading one wiki page finds its rule", metric wiki misses per card) |
| I62 | experiments.md 179 (RX-238) | Reshaped wiki carries slice limits and measured upkeep | Y | N | P | P | rewrite (merge with I61) |
| I63 | experiments.md 189 (RX-216) | Default templates carry the pending process rulings | Y | N | N | P | rewrite (one item: template alignment, with I64 and I127) |
| I64 | experiments.md 197 (RX-267) | mob-defaults docs contain no dates | Y | N | N | P | rewrite (merge into I63) |
| I65 | experiments.md 205 (RX-212) | Every mob re-ranks at every loop boundary | Y | N | N | P | drop-candidate: already enforced (scripts/check-rerank-note.py; TWA re-rank rule) |
| I66 | experiments.md 213 (RX-215) | Every mob reviews each previous adjustment at stand-downs and retros | Y | N | N | P | drop-candidate: now the permanent retro review of the agreement (TWA line 259) |
| I67 | experiments.md 223 (RX-277) | Empty decision vote opens a diagnosis | Y | N | N | P | drop-candidate: superseded by I06 (D178 breaker) |
| I68 | experiments.md 231 (RX-265) | Decision windows launch voters in parallel safely | Y | N | P | P | drop-candidate: superseded by I10 (D174, D228) |
| I69 | experiments.md 240 (RX-213) | Checker rejects an incomplete objection window | Y | N | N | P | rewrite (G-decider; check = the checker's planted-fail test) |
| I70 | experiments.md 248 (RX-218) | Mid-card retro removal does not drop the seat early | P | N | N | N | rewrite (G-decider) |
| I71 | experiments.md 256 (RX-225) | Card mode reads only role lines as the task force | P | N | N | N | drop-candidate (G-bug) |
| I72 | experiments.md 266 (RX-206) | Findings file mirrors the audit register | Y | N | N | P | drop-candidate: coach findings.json now exists and carries open FAIL rows; verify |
| I73 | experiments.md 274 (RX-207) | Findings file history rules are checked | Y | N | N | P | drop-candidate: as I72 |
| I74 | experiments.md 282 (RX-257) | Git-state detectors catch unpushed and hidden work | Y | N | P | P | rewrite: hypothesis detecting unpushed commits shows at each boundary; metric commits ahead of origin = 0; check git rev-list count (now CC-001, I143) |
| I75 | experiments.md 292 (RX-235) | Green commit bodies carry a checked Proof block | Y | N | N | P | rewrite: overlaps I05 and I27; hypothesis, metric, check to be named or fold into I05 |
| I76 | experiments.md 300 (RX-256) | Command-scan reports are readable and trusted | Y | N | N | P | rewrite (G-check of I56) |
| I77 | experiments.md 308 (RX-078) | Ready check rejects a role-only story | Y | N | N | P | drop-candidate: enforced by scripts/check-story-persona.py |
| I78 | experiments.md 316 (RX-072) | Loop paces work against driver allotments | Y | N | N | P | drop-candidate: covered by I13 (probe-fed seat plans) and card-start probes |
| I79 | experiments.md 324 (RX-069) | Loop resumes after a crash or reboot | Y | N | N | P | rewrite (G-loop; reboot-recovery metric: minutes to resume) |
| I80 | experiments.md 332 (RX-139) | Loop re-probes unavailable drivers and restores them | Y | N | N | P | drop-candidate: covered by I13 (repair, not bench) |
| I81 | experiments.md 340 (RX-233) | Evaluate side-by-side pairing tooling before building pairing | P | N | N | N | drop-candidate: pairing is E1 (I37), opt-in and paused |
| I82 | experiments.md 350 (RX-275) | Decide card 211's unproven defects | P | N | N | N | drop-candidate: a retro agenda decision, not a standing improvement |
| I83 | experiments.md 359 | Board scripts fetch the board once per run (GraphQL cost) | P | N | Y | P | drop-candidate (G-bug: performance defect; the metric points per edited card is fine, keep it on the card) |
| I84 | experiments.md 360 | Decider stores only the reply, not Codex banner and prompt echo | Y | N | Y | P | drop-candidate (G-bug) |
| I85 | experiments.md 362 | Counted quorum: one cited Yes passes when other replies are unread | Y | N | Y | P | rewrite (G-decider; protocol change needs its own Decider) |
| I86 | experiments.md 364 | decider.build_prompt asks for a CITE | Y | N | Y | P | drop-candidate: covered by the cite check (D196) and vote template |
| I87 | experiments.md 366 | Runner enforces a time cap for seat turns | Y | N | Y | P | rewrite (merge with I105; metric seat turns past cap; check runner test) |
| I88 | experiments.md 368 | Measure-only premise probe before the slice (D186 not adopted) | Y | N | Y | P | drop-candidate: failed Decider D186 after three votes; objections listed in the entry |
| I89 | experiments.md 370 | Re-ask only the seats a single condition touches | Y | Y | Y | P | drop-candidate: superseded by D187 targeted re-ask and I124 |
| I90 | experiments.md 372 | Each slice S-case gets its own red before the first green | Y | P | Y | P | fits |
| I91 | experiments.md 376 | Built-prompt evidence (SHA) before a live vote | Y | N | N | N | rewrite |
| I92 | experiments.md 377 | One seat policy, per-card backend exclusion, gate seat not the card's subject | Y | N | N | N | rewrite (split into one concern per item) |
| I93 | experiments.md 378 | Probe-age alert before an in-flight line | Y | P | Y | Y | drop-candidate: adopted as D188 (I07) |
| I94 | experiments.md 382 | Seat-start commits match in-flight lines one to one | Y | P | P | P | rewrite (extend the metric of I07) |
| I95 | experiments.md 383 | Integration-test voice for driver, probe, placement, command and commit | Y | N | N | N | rewrite |
| I96 | experiments.md 384 | Monitors on a shared output file can report a false completion | Y | P | N | N | drop-candidate: covered by I11 (monitor matches success, failure and expiry) |
| I97 | experiments.md 385 | Trial dropping one voting seat on small bug cards | Y | P | Y | P | fits |
| I98 | experiments.md 389 | Line-ending check at commit | Y | Y | P | P | drop-candidate: superseded by I15 |
| I99 | experiments.md 390 | Hard timeout and kill in the probe script | Y | P | N | N | drop-candidate (G-bug; driver repair is I13) |
| I100 | experiments.md 391 | "Scope window" category and cap check in window records | Y | P | N | N | rewrite |
| I101 | experiments.md 392 | Evidence-integrity gate before the pre-ship gate | Y | P | N | N | drop-candidate: covered by I05, I09 and I16 |
| I102 | experiments.md 393 | Run the full acceptance project before pushing a harness change | Y | Y | N | N | rewrite: metric CI-red minutes after a harness push; check pre-push hook step |
| I103 | experiments.md 397 | Checker rejects a gate record with no command output lines | Y | P | N | N | drop-candidate: covered by I08 (D190) |
| I104 | experiments.md 398 | Evidence inventory before any scope window | Y | P | N | N | rewrite |
| I105 | experiments.md 399 | Runner-enforced seat time cap (card 217 evidence) | Y | N | P | N | drop-candidate: duplicate of I87 |
| I106 | experiments.md 400 | Briefs for file-writing seats carry the LF instruction | Y | Y | P | P | drop-candidate: superseded by I15 |
| I107 | experiments.md 401 | Machine check of a D189 numeric-claims table | Y | P | N | N | rewrite |
| I108 | experiments.md 405 | Adopt the owner's inbox as the channel for owner decisions and proposals | Y | P | N | N | drop-candidate: adopted (D299, inbox read at every boundary; checked by CC-002) |
| I109 | experiments.md 406 | How a Codex build seat's work is committed now its shell works | Y | N | N | N | drop-candidate: a procedure fixed in .mob/records/297/machine-fix-2026-11-06.md |
| I110 | experiments.md 409 | Which card format serves the mob best (contract vs Connextra plus Gherkin vs hybrid) | N | N | N | N | rewrite: hypothesis one card format cuts review findings per card; metric findings per card by format; check card-format counted from the board |
| I111 | experiments.md 412 | Bring Muse into the driver rotation | Y | P | P | P | drop-candidate: duplicate of I130 (card 310) and covered by I13 |
| I112 | experiments.md ~416 | Checker for the inbox log (reconcile inbox-log.jsonl with acknowledged entries) | Y | N | N | Y | drop-candidate: duplicate of I131 and CC-002 |
| I113 | experiments.md ~417 | A slice states whether its red passes or fails on any machine | Y | Y | P | P | rewrite (add metric: reds whose result differs on Linux CI vs the dev machine; check: red run on both) |
| I114 | experiments.md ~418 | Gate with a blocked shell says "SHIP on facilitator-run evidence" | Y | N | N | N | drop-candidate: this is D190's own rule (I08), a miss not a new item |
| I115 | experiments.md ~419 | A gate or voting seat's launch is scripted, not typed | Y | P | N | N | rewrite: metric launches failed by quoting per card; check launcher test |
| I116 | experiments.md ~420 | One task-force round for a bug card whose cause the probe confirms | Y | N | Y | N | rewrite (not picked; add check) |
| I117 | experiments.md ~421 | Evidence box per card; audit bundle per Done check | Y | N | N | N | drop-candidate: near-duplicate of D190 (I08) |
| I118 | experiments.md ~422 | Seats that return no reply are a seat failure, not a driver ban | Y | N | N | N | drop-candidate: covered by I06 and I13 |
| I119 | experiments.md 424 | Protocol conformance of a Decider result (coach catches a re-read vote) | Y | P | N | N | drop-candidate: duplicate of I128 and I129 |
| I120 | experiments.md 428 | Probe script's Codex half hung 18 minutes | Y | N | N | N | drop-candidate: fix applied (codex_nostore.py); evidence only; see I99 |
| I121 | experiments.md 441 (316) | Gate runs narrow suites and checks each failure path | Y | Y | Y | Y | drop-candidate: adopted as D193 (I02) |
| I122 | experiments.md 446 (322) | Cite check normalises case and punctuation; echoes re-asked (D196, 3-card trial) | Y | Y | P | Y | rewrite: adopted trial not in the Experimental section; add it there with metric format re-asks per window |
| I123 | experiments.md 451 (320) | Decisions conclude without stalling (outlier's promise) | Y | Y | N | N | drop-candidate: applied in the Decider protocol text |
| I124 | experiments.md 455 (319) | Every seat reviews an amendment before a decision is recorded | Y | P | N | Y | rewrite (hypothesis: fewer late Nos; metric Nos after amendment; check runner records every seat's reply) |
| I125 | experiments.md 459 (321) | A wait never leaves the mob idle | Y | Y | Y | N | drop-candidate: adopted as I11 (D230) |
| I126 | experiments.md 464 (317) | A card that names no consumer value cannot reach Ready | Y | N | N | Y | drop-candidate: enforced by scripts/check-story-persona.py |
| I127 | experiments.md 468 (318) | New mob starts from templates carrying the core rulings | Y | N | N | Y | rewrite (merge into I63) |
| I128 | experiments.md 472 (312) | Decider record rejected when its result does not follow from votes | Y | P | N | Y | rewrite (check exists in part: scripts/check-decider-recorded.py; add hypothesis, metric wrong passes per quarter) |
| I129 | experiments.md 476 (311) | Coach scores a vote as written | Y | P | N | Y | drop-candidate: the coach seat exists (TWA line 485) |
| I130 | experiments.md 480 (310) | Board keeps moving when a driver's quota runs out; Muse as fourth driver | Y | P | N | Y | drop-candidate: seat rotation and probe rules (I13, D236) cover it |
| I131 | experiments.md 484 (308) | Owner rulings and replies recorded where a check can verify them | Y | P | N | Y | drop-candidate: superseded by D299 and CC-002 (I144) |
| I132 | experiments.md 488 (305) | Codex build-seat commands go through the delete scan | Y | P | N | Y | drop-candidate: superseded by card 413 (Done); remaining gap is bug 414 |
| I133 | experiments.md 492 | Proposal for an "Experimental" section in the TWA | Y | Y | N | N | drop-candidate: applied at D199 (line 499 of the same file) |
| I134 | experiments.md 502, 518 | Dimensions of Difficulty sizing matrix (D208 failed) | Y | Y | N | N | rewrite: binary yes or no flag per dimension (owner's input); hypothesis fewer cards held for scope or unknowns; metric holds per card; check Ready-check refusal fixtures |
| I135 | experiments.md 524 | What turns a Yes into a No (input to the next retro) | P | P | P | N | rewrite: hypothesis carrying an outlier's condition cuts re-rounds; metric rounds and minutes per decision; check runner tally |
| I136 | experiments.md 531 | Declaration preflight (D215 failed) | Y | P | N | N | drop-candidate: failed Decider D215; overlaps I12 and the D158 checklist (I26) |
| I137 | experiments.md 534 | Publish card 188 does not depend on the v0.1 bar's required cards | Y | Y | N | N | drop-candidate from the process list: a release dependency; fix the Depends on line of card 188 |

## Source 3: ~/.mob-inbox/avowry.md, entries under "## OPEN"

| id | where | summary | a | b | c | d | call |
|---|---|---|---|---|---|---|---|
| I138 | inbox 16 (13:20 PT, Dispatch) | Pre-push hook takes about 28 minutes (1115 s measured) and blocks push-on-commit; fix first (cards 440, 445) | Y | P | Y | P | rewrite: hypothesis a hook under 1 minute makes push-on-commit practical; metric hook minutes per push; check timed hook run in CI and a planted-fail test of the batched history read |
| I139 | inbox 29 (12:31 PT addendum) | Owner proposal: retire any standalone process or parked-item list; fold items into retro hypothesis records | Y | Y | N | N | rewrite: metric items outside a retro hypothesis record = 0; check a script that scans the standalone lists listed below |
| I140 | inbox 31 (12:25 PT, A) | Push every commit right after writing; user-affecting commits sit behind a default-OFF feature flag | Y | P | N | P | rewrite: metric commits ahead of origin at each boundary = 0; check git rev-list count and a flag-default test (see I143) |
| I141 | inbox 31 (12:25 PT, B) | Topic routing: requests routed to the owning bot, split across owners | Y | N | N | N | rewrite: metric misrouted requests per week; check a routing log line per request |
| I142 | inbox 38 (12:12 PT) | Coach issues a corrective checklist; mob works it at every feedback loop until cleared; each check has evidence | Y | N | N | Y | rewrite: metric open checklist age in loops; check coach re-audit row (the owner's addendum already demands an evidence test per check) |
| I143 | inbox 44 (15:54 PT) CC-001 | Push on commit, push-log.jsonl, ahead count 0 | Y | N | Y | Y | fits (add one hypothesis line) |
| I144 | inbox 44 (15:54 PT) CC-002 | Inbox read at every boundary (inbox_open.py count in each loop record) | Y | N | Y | Y | fits (add one hypothesis line) |

## Source 4: GitHub process and tooling cards

### 4a: Ready or In Progress on Phrase Board (project 1), process or tooling in nature

| id | where | summary | a | b | c | d | call |
|---|---|---|---|---|---|---|---|
| I145 | #443 Ready | Wall-clock guard judges a nested class by its own collection | Y | N | N | Y | rewrite (G-check: the check of I18) |
| I146 | #444 Ready | Lock properties checked through every override | P | N | N | Y | drop-candidate (G-bug: test hardening) |
| I147 | #446 Ready | Gate builds the CLI before the tests | Y | Y | N | Y | rewrite (G-check: part of I02) |
| I148 | #447 Ready | Full Python suite passes on main and runs in CI so a stale pin fails the day it goes stale | Y | Y | P | Y | fits |
| I149 | #460 Ready | Nested dotnet helper scans catch forms that fool them | P | N | N | Y | drop-candidate (G-bug: test hardening) |
| I150 | #461 Ready | A timed-out test process reports its command and output | Y | N | N | Y | drop-candidate (G-bug) |
| I151 | #465 Ready | A new card gets a Rank when created | Y | Y | N | P | rewrite: metric cards outside Ready order = 0; check board script test |
| I152 | #468 Ready | Kickoff declaration records the picker output; a check compares with the live board | Y | N | N | Y | rewrite (G-check: part of I12) |
| I153 | #514 Ready | rerank.py tests pin page-2 query and rate limit | N | N | N | Y | drop-candidate (G-bug: test pins) |
| I154 | #515 Ready | Board scripts' gh runner does not retry a rate limit on short waits | Y | N | N | P | drop-candidate (G-bug) |
| I155 | #520 Ready | Retro follow-up checker accepts only a filed id or a real reason | Y | N | N | Y | rewrite (G-check: check of the retro follow-up rule, TWA line 259) |
| I156 | #523 Ready | Retro pick checker's untested rules are pinned | N | N | N | Y | drop-candidate (G-bug: test pins) |
| I157 | #524 Ready | Refactor comparison script runs a checker before and after on same fixtures | Y | N | N | Y | rewrite (G-check: part of I28 byte parity) |
| I158 | #527 Ready | Retro push check names retros relative to the repository root | Y | N | N | Y | drop-candidate (G-bug: also carries the home-path concern of I14) |
| I159 | #530 Ready | Re-rank note check asks git once per folder; edges pinned | N | N | N | Y | drop-candidate (G-bug: test pins) |

### 4b: Twins on Mob Board (Todo, not Ready) of RX entries in experiments.md (same item twice; call as the RX row)

| id | where | summary | a | b | c | d | call |
|---|---|---|---|---|---|---|---|
| I160 | #220 | Twin of I43 (RX-220) | Y | N | N | P | rewrite (G-loop) |
| I161 | #221 | Twin of I44 | Y | N | N | P | rewrite (G-loop) |
| I162 | #222 | Twin of I45 | Y | N | N | P | rewrite (G-loop) |
| I163 | #223 | Twin of I46 | Y | N | N | P | rewrite (G-loop) |
| I164 | #224 | Twin of I47 | Y | N | N | P | rewrite (G-loop) |
| I165 | #62 | Twin of I48 | Y | N | N | P | drop-candidate: same as I01 |
| I166 | #65 | Twin of I49 | Y | N | N | P | drop-candidate: covered by I20 |
| I167 | #68 | Twin of I50 | Y | N | N | P | drop-candidate: as I50 |
| I168 | #70 | Twin of I51 | Y | N | N | P | drop-candidate: as I51 |
| I169 | #66 | Twin of I52 | Y | N | N | P | rewrite (G-loop) |
| I170 | #269 | Twin of I53 | Y | N | N | P | drop-candidate: superseded by I15 |
| I171 | #272 | Twin of I54 | Y | N | N | P | drop-candidate: superseded by I15 |
| I172 | #287 | Twin of I55 | P | N | N | N | drop-candidate (G-bug) |
| I173 | #255 | Twin of I56 | Y | N | N | P | rewrite (G-check) |
| I174 | #271 | Twin of I57 | P | N | N | N | rewrite (G-loop) |
| I175 | #273 | Twin of I58 | Y | N | N | P | rewrite (as I58) |
| I176 | #280 | Twin of I59 | P | N | N | N | drop-candidate (G-bug) |
| I177 | #285 | Twin of I60 | P | N | N | N | drop-candidate (G-bug) |
| I178 | #236 | Twin of I61 | Y | N | N | P | rewrite (as I61) |
| I179 | #238 | Twin of I62 | Y | N | P | P | rewrite (as I62) |
| I180 | #216 | Twin of I63 | Y | N | N | P | rewrite (as I63) |
| I181 | #267 | Twin of I64 | Y | N | N | P | rewrite (as I63) |
| I182 | #212 | Twin of I65 | Y | N | N | P | drop-candidate: already enforced (check-rerank-note.py) |
| I183 | #215 | Twin of I66 | Y | N | N | P | drop-candidate: TWA line 259 |
| I184 | #277 | Twin of I67 | Y | N | N | P | drop-candidate: superseded by I06 |
| I185 | #265 | Twin of I68 | Y | N | P | P | drop-candidate: superseded by I10 |
| I186 | #213 | Twin of I69 | Y | N | N | P | rewrite (G-decider) |
| I187 | #218 | Twin of I70 | P | N | N | N | rewrite (G-decider) |
| I188 | #225 | Twin of I71 | P | N | N | N | drop-candidate (G-bug) |
| I189 | #206 | Twin of I72 | Y | N | N | P | drop-candidate: findings.json exists |
| I190 | #207 | Twin of I73 | Y | N | N | P | drop-candidate: findings.json exists |
| I191 | #257 | Twin of I74 | Y | N | P | P | rewrite (as I74) |
| I192 | #235 | Twin of I75 | Y | N | N | P | rewrite (as I75) |
| I193 | #256 | Twin of I76 | Y | N | N | P | rewrite (G-check) |
| I194 | #78 | Twin of I77 | Y | N | N | P | drop-candidate: enforced by check-story-persona.py |
| I195 | #72 | Twin of I78 | Y | N | N | P | drop-candidate: covered by I13 |
| I196 | #69 | Twin of I79 | Y | N | N | P | rewrite (G-loop) |
| I197 | #139 | Twin of I80 | Y | N | N | P | drop-candidate: covered by I13 |
| I198 | #233 | Twin of I81 | P | N | N | N | drop-candidate: E1 paused |
| I199 | #275 | Twin of I82 | P | N | N | N | drop-candidate: retro agenda, not a standing item |

### 4c: Other process or tooling cards open on the board (Mob Board Todo, or on no board listing), no RX twin

| id | where | summary | a | b | c | d | call |
|---|---|---|---|---|---|---|---|
| I200 | #67 | Loop: on Done run the retro and re-rank, then the next card | Y | N | N | P | drop-candidate: covered by the cycle-start checklist and I11 roll-on rule (D305, D307) |
| I201 | #246 (proposal) | Mob-process UI and XP information radiators | Y | P | N | N | drop-candidate: duplicate of E2 (I38) |
| I202 | #232 | A seat driver never opens a browser or other UI on the shared machine | Y | P | N | P | rewrite: metric focus-stealing incidents per card; check launcher test |
| I203 | #270 | A Grok decision seat receives its whole prompt and casts a vote | Y | N | N | P | drop-candidate (G-bug) |
| I204 | #279 | The Muse reader reads Muse's real tool records | Y | N | N | P | drop-candidate (G-bug) |
| I205 | #282 | A seat's prompt reaches it without placeholder rewriting | Y | N | N | P | drop-candidate (G-bug) |
| I206 | #286 | A NO OBJECTION reply is stored as no objection | Y | N | N | P | drop-candidate (G-bug) |
| I207 | #293 | A vote's cite is read from the seat's reply, not an echo | Y | N | N | P | rewrite (G-check: check of I122) |
| I208 | #300 | A legacy turn on a Codex machine whose shell cannot start is refused | Y | N | N | P | drop-candidate (G-bug) |
| I209 | #301 | The command probe cannot be passed by copying its nonce | Y | N | N | P | drop-candidate (G-bug) |
| I210 | #307 | Two overlapping decision runs do not fail each other's seat-use check | Y | N | N | P | drop-candidate (G-bug) |
| I211 | #315 | A decision run that cannot register its vote lock starts without warning | Y | N | N | P | drop-candidate (G-bug) |
| I212 | #323 | A plain commit or push is refused while another writer holds the checkout | Y | P | N | P | rewrite (G-check: check of I35 one driver per tree) |
| I213 | #327 | A short commit hash that reads as d plus digits is refused | Y | N | N | P | drop-candidate (G-bug) |
| I214 | #338 | A guard test names line 156 of the agreement by number | Y | N | N | P | drop-candidate (G-bug) |
| I215 | #385 | Generated board files name the product owner by first name | Y | N | N | P | drop-candidate (G-bug, privacy) |
| I216 | #390 (377) | A seat plan is checked against the live probe | Y | Y | N | P | rewrite (G-check: the tooling card of I13) |
| I217 | #397 | Card 370 test N1 fails on main in a full clone | Y | N | N | Y | drop-candidate (G-bug) |
| I218 | #398 | Spaced account name before a closing character keeps its second word | Y | N | N | Y | drop-candidate (G-bug; scrubber for I14) |
| I219 | #399 (378) | Prompts to an external driver are refused when they hold the account name | Y | Y | N | P | rewrite (G-check: the tooling card of I14) |
| I220 | #405 | Seat-use lock can be taken twice | Y | N | N | P | drop-candidate (G-bug) |
| I221 | #406 | Five mob-defaults tests fail on main | Y | N | N | Y | drop-candidate (G-bug) |
| I222 | #409 | probe_all.py writes prompt files into the repository root | Y | N | N | P | drop-candidate (G-bug) |
| I223 | #414 | Muse, agy and Codex seats not enforced against recursive deletes | Y | N | N | P | drop-candidate (G-bug; the open gap of I132) |
| I224 | #440 | Pre-push process check reads history in a few batched git calls, under a minute | Y | P | Y | P | rewrite (same item as I138) |
| I225 | #445 | Pre-push process check takes 13 minutes; HTTPS pushes fail behind it | Y | P | Y | P | rewrite (same item as I138; merge with I224) |

---

## Standalone lists or files whose job is to hold process items (what the owner's proposal would retire)

| id | list or file | what it holds | items counted | note |
|---|---|---|---|---|
| L1 | docs/retros/experiments.md (538 lines) | The process backlog: RX entries, parked retro bullets, 3xx proposals, retro inputs; it is "the backlog file" | I42 to I137 (96) | Main retire target. Its header still says process items are not board cards. |
| L2 | docs/experiments/E1 to E5 (5 files) | One experiment per file with hypothesis and metric | I37 to I41 (5) | Already in the frame; candidates to fold into the TWA experimental section or the card's retro as a hypothesis record. |
| L3 | Mob Board (GitHub Project 2), "Todo" process cards | About 75 process cards, 40 of them twins of RX entries | I160 to I225 (66 rows here) | Kept alive despite the 2026-11-07 ruling that process improvements are not issues. |
| L4 | Phrase Board Ready column, tooling-labelled cards | Gate, board-script and checker cards | I145 to I159 (15) | Mixed with product cards; most are the check (d) of a behaviour. |
| L5 | ~/.mob-inbox/avowry.md, OPEN and ACKNOWLEDGED | Owner and Dispatch proposals plus coach findings; routes proposals into L1 | I138 to I144 (7 OPEN) | A channel more than a list; the proposal routes into a Decider, not a backlog. |
| L6 | TWA "Experimental values, principles and practices" (lines 487 to 597) | Trial practices, each with a hypothesis, metric and Decider | I01 to I36 (36) | This is the destination form of the frame, not a retire target. |

Not lists (checked, not counted): docs/decisions/*.md (decision records, history of adopted items), per-card retros docs/retros/card-*.md and the four older retros (the natural home of retro hypotheses and follow-ups), .mob/records/*/agreement-candidate.md (copies of the template), docs/process-wiki/ (rules and briefs), docs/PROCESS-CHECKS.md (describes the D134 checker), MOB.md (generated status).

---

## Totals

Raw rows: 225 (I01 to I225). The 40 Mob Board twins (I160 to I199) repeat an RX entry, so unique items: 185.

Per call (raw rows): fits 40, rewrite 80, drop-candidate 105.

Per call, unique items (twins removed): fits 40, rewrite 61, drop-candidate 84. (Twin rows: 19 rewrite and 21 drop-candidate, always the same call as the RX row.)

Per source (fits / rewrite / drop-candidate):

| source | rows | fits | rewrite | drop-candidate |
|---|---|---|---|---|
| 1. TWA experimental section (I01 to I36) | 36 | 32 | 3 | 1 |
| 2a. docs/experiments E1 to E5 (I37 to I41) | 5 | 3 | 1 | 1 |
| 2b. docs/retros/experiments.md (I42 to I137) | 96 | 2 | 39 | 55 |
| 3. Inbox OPEN entries (I138 to I144) | 7 | 2 | 5 | 0 |
| 4a. Board cards Ready or In Progress, process or tooling (I145 to I159) | 15 | 1 | 6 | 8 |
| 4b. Board twins of RX entries, Mob Board Todo (I160 to I199) | 40 | 0 | 19 | 21 |
| 4c. Other process cards, Mob Board Todo (I200 to I225) | 26 | 0 | 7 | 19 |
| all | 225 | 40 | 80 | 105 |

Reading the totals: the TWA section is already in the frame (32 of 36 fit). The weight of the drop-candidates is in docs/retros/experiments.md and the board cards: most are tooling defects (G-bug, about 40 rows), items already adopted into the TWA or enforced by a script (about 45 rows) and twins. Of the 80 rewrite rows, about 25 are checks (G-check or G-decider) that become the (d) of an existing behaviour rather than a new hypothesis. Every call is a first pass for the Decider and needs a read of the card or entry marked "verify" before it is acted on.
