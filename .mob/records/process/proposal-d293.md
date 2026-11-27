# D293: the mob startup runbook, and the Decider protocol's references kept current

Proposer: the facilitator, under the owner rulings of 2026-11-27 08:51 PT ("We should have some sort of mob startup directions": a durable runbook a fresh session follows top to bottom, suggested path docs/mob/STARTUP.md, pointing to cycle-start.md and the agreement rather than duplicating them) and 10:02 PT (confirm the Decider protocol definition, checklists/decider.md and docs/decisions/DECIDERS.md, is current and referenced from the agreement and the runbook; record each decision as D###). Card 201 is Done, so this comes next under D291.

Findings: checklists/decider.md names a gate `mob_process.py record` that no longer exists (the script's commands are check, write-mob-md and seat-prompt) and leaves out the rules adopted since (D171's exact CITE, D289's qwen heavy run, the tally copied from decider-result.json, the 08:49 scope). docs/decisions/DECIDERS.md is current. The agreement references neither file. checklists/session-start.md exists and stays; the runbook points to it.

## The proposal
1. Add docs/mob/STARTUP.md with the text below (seven sections in the owner's outline order, each pointing to its source rule).
2. Replace checklists/decider.md with the text below.
3. In TEAM_WORKING_AGREEMENT.md, append to the Decider protocol's Principle line (no new line, so no pinned line number moves): " The checklist for every run is checklists/decider.md, the record format is docs/decisions/DECIDERS.md, and a fresh session starts from docs/mob/STARTUP.md (D293)."
4. In checklists/session-start.md, append to its When line: " The full startup order is docs/mob/STARTUP.md (D293)."

## docs/mob/STARTUP.md
# Mob startup runbook

A fresh Avowry session follows this page from top to bottom before any card work (owner ruling 2026-11-27 08:51 PT; Decider D293). It points to the rules rather than repeating them: the agreement (TEAM_WORKING_AGREEMENT.md), the session-start checklist (checklists/session-start.md), the cycle-start checklist (docs/process-wiki/rules/cycle-start.md) and the Decider checklist (checklists/decider.md) are the sources, and where this page and they differ, they win.

## 1. Services, logins and quota

- Probe every AI seat in the pool afresh: `env -u CURSOR_AGENT python <mob-defaults>/probe_all.py --repo ~/projects/phrase-lang --timeout 120` (the session's CURSOR_AGENT variable is unset for cursor-agent). The probe rows land in .mob/records/probes/. A seat that is not ok is logged and skipped; no seat is used without an ok probe from this cycle start (cycle-start step 3).
- An expired login is the product owner's to renew; the facilitator reports which service and what the probe said, and goes on with the healthy seats.
- Staffing follows the standing rulings: Claude is an equal driver; grok and cursor-agent take at most one non-primary fallback seat each per card, only when no claude, agy, codex or qwen seat probes ok, with the reason in the seat log; every qwen seat is a heavy run (D289); agy reads through the facilitator's committed bundles (D292). The agreement's Staffing and Driver availability sections hold the rest.

## 2. Roles and sessions

- The facilitator session (its name and session id) and the coach session (avowry-coach, its id in %USERPROFILE%/.mob-coach/avowry/SESSION.txt) are written in the first cycle's notes. Drivers and navigators are fresh contexts started per seat; each one's context id goes in .mob/records/seat-use.jsonl through seat_log.py.
- The coach is woken only with `powershell -NoProfile -File %USERPROFILE%/.mob-coach/avowry/wake-coach.ps1 -Wait`, after the cycle's commit and its cycles.jsonl line (D287, D288). Exit 1 is an open FAIL: the line stops until the coach resolves it. Never edit findings.json and never resume the coach any other way.

## 3. Duplicate sessions

- A second session doing the same role is closed only after it is verified idle: read its process's command line by PID (never pick a process by name), confirm it is the duplicate and that it holds no lock and no running seat, then stop it by its session id (`claude stop <id>`). Write what was checked and the id that was stopped in the cycle notes. Another mob's sessions and locks are never touched.

## 4. Inbox, rulings and decisions

- Read the inbox (`python <mob-defaults>/inbox_open.py %USERPROFILE%/.mob-inbox/avowry.md`), acknowledge and apply every OPEN OWNER RULING with a time read from `date -u`, and log each in .mob/records/inbox-log.jsonl (cycle-start step 1).
- Read the coach's latest.md and the open findings (cycle-start step 2), the Restart here block of HANDOFF.md (checklists/session-start.md), and the decision index docs/decisions/INDEX.md for the newest D numbers.

## 5. The loop

- Pick the top-ranked Ready card on the live board (or log why not), take its kickoff with a top-5 Ready snapshot and a Decider, then run the full loop: test-first red, green and refactor, review, sign-off, the gate (D296: `dotnet build src/Avowry.Cli` first, then `dotnet test Avowry.sln --filter "Status!=Pending"`, under heavy-avowry.lock), a fast-forward merge (D296), records, the retro, every retro idea filed as a card, the re-rank through a Decider, Done, and the next top card. The agreement's Continuous loop and the checklists under checklists/ hold each step.

## 6. Escalation

- Process questions (waking, retro and board mechanics, rotation, permission scoping, content choices) go to the mob's Decider (checklists/decider.md; the agreement's Decider protocol) and are recorded as numbered D### decisions (owner rulings 2026-11-27 08:49 and 10:02 PT).
- Only product or owner decisions, spending, credentials, and matters the product owner's standing rules reserve go to the product owner, as a one-word decision where possible (the agreement's Escalation section).

## 7. When stuck

- Find the root cause, try a fix, and report both (an inbox entry or a Dispatch note); never just stop or pause. Stop only on the owner's word, on an open coach FAIL, or by skipping an out-of-quota seat (cycle-start step 6).

## checklists/decider.md

# Any Decider

When: whenever a Decider runs: at refinement, at a cycle boundary, at a retro, or for any process or content question (owner rulings 2026-11-27 08:49 and 10:02 PT: the mob settles waking, retro and board mechanics, rotation, permission scoping and content choices itself, by Decider). The loops that run one point here; the protocol itself is the agreement's Decider protocol section, and the record format is docs/decisions/DECIDERS.md.

- One concrete proposal, committed as a file, ending with the CITE instruction. Evidence: the proposal file named in the Decider record.
- The voters are the declared roles of the card's task force (for a process question: architect, dev and qa), each filled by a probed model in its own fresh context (`decider.py --roles ROLE=MODEL,...`); the facilitator votes only when it fills a declared role. Two qwen roles never share one vote (one local model slot). Evidence: the probe taken for the Decider and the ballots.
- A qwen role is a heavy run (D289): the other mobs' heavy-*.lock files are checked by PID first, heavy-avowry.lock is taken and released, and the lock lines go in the record. Evidence: the lock lines in the Decider record.
- Each ballot reads `<role> (<model>): vote (reason)`. A ballot counts only when its CITE copies six or more words of the proposal exactly (D171); an uncounted ballot is re-asked once, and if it is still uncounted the role is filled by the next seat in least-recently-used order. Evidence: decider-result.json's counted_seats.
- No role is absent without probe evidence. Evidence: the probe taken for the Decider.
- The tally line in the record is copied from decider-result.json (result, counted seats, counts), never retyped, and names every uncounted role. Evidence: the tally in the Decider record. Card: #23
- The record is appended to its area file under docs/decisions/, gets one entry in docs/decisions/areas.json, and the index is rebuilt (`python scripts/build-decisions-index.py`, checked by `python scripts/check-decisions-index.py`, which the pre-commit hook runs). Gate: `scripts/check-decisions-index.py`.

## Vote
Yes adopts the four changes as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
