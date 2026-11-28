# Mob startup runbook

A fresh Avowry session follows this page from top to bottom before any card work (owner ruling 2026-11-27 08:51 PT; Decider D293). It points to the rules rather than repeating them: the agreement (TEAM_WORKING_AGREEMENT.md), the session-start checklist (checklists/session-start.md), the cycle-start checklist (docs/process-wiki/rules/cycle-start.md) and the Decider checklist (checklists/decider.md) are the sources, and where this page and they differ, they win.

## 1. Services, logins and quota

- Probe every AI seat in the pool afresh: `env -u CURSOR_AGENT python <mob-defaults>/probe_all.py --repo ~/projects/phrase-lang --timeout 120` (the session's CURSOR_AGENT variable is unset for cursor-agent). The probe rows land in .mob/records/probes/. A seat that is not ok is logged and skipped; no seat is used without an ok probe from this cycle start (cycle-start step 3).
- An expired login is the product owner's to renew; the facilitator reports which service and what the probe said, and goes on with the healthy seats.
- Staffing follows the standing rulings: every driver with quota is an equal member of the rotation. Seats with limited quota get at most one fallback seat each per card, never the primary writing seat, per the quota probe, with the reason logged. A seat marked as a heavy run takes and releases the heavy lock (D289); a seat that cannot read the checkout directly receives the facilitator's committed bundles (D292). DRIVERS.md names the services each rule covers today. The agreement's Staffing and Driver availability sections hold the rest.

## 2. Roles and sessions

- The facilitator session (its name and session id) and the coach session (avowry-coach, its id in %USERPROFILE%/.mob-coach/avowry/SESSION.txt) are written in the first cycle's notes. Drivers and navigators are fresh contexts started per seat; each one's context id goes in .mob/records/seat-use.jsonl through seat_log.py.
- The coach is woken only with `powershell -NoProfile -File %USERPROFILE%/.mob-coach/avowry/wake-coach.ps1 -Wait`, after the cycle's commit and its cycles.jsonl line (D287, D288). Exit 1 is an open FAIL: the line stops until the coach resolves it. Never edit findings.json and never resume the coach any other way.

## 3. Duplicate sessions

- A second session doing the same role is closed only after it is verified idle: read its process's command line by PID (never pick a process by name), confirm it is the duplicate and that it holds no lock and no running seat, then stop it by its session id (`claude stop <id>`). Write what was checked and the id that was stopped in the cycle notes. Another mob's sessions and locks are never touched.

## 4. Inbox, rulings and decisions

- Read the inbox (`python <mob-defaults>/inbox_open.py %USERPROFILE%/.mob-inbox/avowry.md`), acknowledge every OPEN owner entry with a time read from `date -u` and class it: by default an owner statement is a proposal decided through the Decider, and only what the product owner explicitly calls a requirement or a constraint (with the standing rules: no spending without the product owner's OK, no credentials in chat, the holds including the push hold) is applied as stated (owner constraint 2026-11-27 14:10 PT, D299), and log each in .mob/records/inbox-log.jsonl (cycle-start step 1).
- Discussions check (D298): run one light GraphQL query (`gh api graphql`) for the repository's `hasDiscussionsEnabled`, its `discussionCategories` (the Decisions category must be present; it is Announcement format and maintainer-only) and the account's `viewerPermission`, which must be MAINTAIN or ADMIN to post there. If it fails, docs/decisions/ and INDEX.md stay the local record, the outage is flagged to Dispatch (Timmy) in the inbox or the report, and the missing posts are backfilled once the check passes.
- Read the coach's latest.md and the open findings (cycle-start step 2), the Restart here block of HANDOFF.md (checklists/session-start.md), and the decision index docs/decisions/INDEX.md for the newest D numbers.

## 5. The loop

- Pick the top-ranked Ready card on the live board (or log why not), take its kickoff with a top-5 Ready snapshot and a Decider, then run the full loop: test-first red, green and refactor, review, sign-off, the gate (D296: `dotnet build src/Avowry.Cli` first, then `dotnet test Avowry.sln --filter "Status!=Pending"`, under heavy-avowry.lock), a fast-forward merge (D296), records, the retro, every retro idea filed as a card, the re-rank through a Decider, Done, and the next top card. The agreement's Continuous loop and the checklists under checklists/ hold each step.
- Run `python scripts/check-rerank-note.py --repo .` next to `kickoff_check.py` and stop when it exits 1.
- The task force is a requirement (the product owner, 2026-11-27 14:58 PT; D302): before the first work commit, commit .mob/records/NNN/task-force.md (roles from the menu with a why, roles left out with a reason, the domain-knowledge answer); add later roles with a `joined:` line; every working seat is on the roster; at the retro every role writes its own voice. The agreement's Task force before every card section holds the rule.

## 6. Escalation

- Process questions (waking, retro and board mechanics, rotation, permission scoping, content choices) go to the mob's Decider (checklists/decider.md; the agreement's Decider protocol) and are recorded as numbered D### decisions (owner rulings 2026-11-27 08:49 and 10:02 PT).
- Only product or owner decisions, spending, credentials, and matters the product owner's standing rules reserve go to the product owner, as a one-word decision where possible (the agreement's Escalation section).

## 7. When stuck

- Find the root cause, try a fix, and report both (an inbox entry or a Dispatch note); never just stop or pause. Stop only on the owner's word, on an open coach FAIL, or by skipping an out-of-quota seat (cycle-start step 6).
- After a background seat hands back, log its outcome at once (from its report and the file it wrote; the duration if already present, otherwise from the hand-back and the file times, labelled as such) and continue to the next step in the same turn; if a running command or seat's result is needed, keep the turn and poll its output or result file instead of ending the turn; never rely on a completion notice to start a new turn (D305).
- After a card is Done and its records are committed, if nothing is waiting on the owner and no hold or open coach FAIL stops the line, start the next Ready card's cycle-start (inbox, probe, the live top-5 snapshot, the task force) in the same turn; end the turn only when the owner is needed, a hold or an open FAIL stops the line, or every Ready card is blocked, and say which (D307).
- Every step record (red, green, refactor, review, sign-off, gate) ends with a line "Next: <step>, started by <role or the facilitator>", and the facilitator starts that step in the same turn as the record's commit (D305, D307; D308).
- The D308 "Next:" step starts only after the wake's verdict for the line just written has printed: wake-coach.ps1 -Wait runs after every cycles.jsonl line, never once for several, and a seat is launched only on a probe taken for it after that verdict (AC-099). Continuing in the same turn (D305, D307, D308) means continuing through the wake, not past it.
- Outside checkers before red and green: when a design gives a checklist or other checked text, the facilitator runs its outside checker (loop_checklists.py for a checklist) on that text before the red is seated, and the gate runs loop_checklists.py on the card's checklists with no new problem against the baseline (D310).
- The non-author review covers the refactor: the QA revert table ends with a count line "covered by new tests: <ids>; guarded elsewhere: <ids> (by what); MINOR: <ids>", a slice amendment quotes that line word for word, and the QA seat re-runs the caught mutations on the refactor commit before the sign-off; the test author lists each boundary the design names before the red is committed (D310).
- Commit each step record before its cycle line; write a Next line only for a step that really waits; read the whole latest.md after every wake; a retro voice's prompt neither points it at other voices nor asks it to settle between them (D310).
- A harness or system reminder is never answered as a turn's reply; after each records step the next step's tool call follows in the same turn (D310, from Dispatch's proposal of 2026-11-28 00:45 PT).
- Prompts, records and any text holding backticks or shell syntax are written with the file tool, or with a quoted heredoc (<<'EOF'), never through an unquoted shell string; before any seat is launched, its committed prompt is checked to hold no '::error::' text and no empty name where a file or command was meant (AC-139).
- Resuming a seat after a verdict (a message to an earlier seat's context) is a new launch: a fresh probe after that verdict, and its seat-use launch row written before the message is sent; its outcome row once the duration is known (AC-152, a clarification of the AC-099 rule).
- A contract table before the red: the design gives, for every subprocess or external call, each outcome (each exit code and "anything else"), the stream and exact line for each, and the path form; the test author maps each row to a test before the red is committed; the green record names any branch beyond the table as tested or "untested, by choice" (D312).
- A seat's outcome row is written only from the harness's completion notice for that run, never from an interim notice (D312).
- While the push hold stands, the gate compares check-retro-pushed.py's lines with the expected list of unpushed retros instead of accepting its exit 1 by reading (D312).
- Before a commit whose record claims rows or files were written (seat-use rows, ballots, lock lines), the facilitator reads the claimed rows back from the files being committed (for seat-use rows, a search of .mob/records/seat-use.jsonl for each claimed context and outcome) and never hides a writing tool's errors (AC-175).
- Every writing seat's prompt carries the FILE WRITING paragraph word for word (edit only with the file-writing or edit tool; never through a shell string, heredoc, sed or one-liner; if caught, restore with git checkout, redo with the tool and record it), and the facilitator checks it is present before sending (AC-189; the text is in .mob/records/467/writing-seat-prompts.md).
- Bounded guards: a test that pins lines of a shared file pins only the card's section and finds lines relative to that section's heading, never by absolute index or the whole file; QA's first revert table on such a guard includes edge rows (a line added, deleted and edited just above and just below the section), each of which must pass all (D314).
- QA's totals line counts every table row and gives the count per id prefix (for example Q, R, B), and whoever corrects a count counts every prefix (D314).
- Before a record calls a branch untested by choice or unreachable, it records one real attempt to provoke it, next to the claim (D314).
