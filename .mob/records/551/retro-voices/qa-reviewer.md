<!-- Card 551 retro voice, qa-reviewer: saved by the facilitator from the seat's reply, read-only in the repository (prompt .mob/records/551/prompt-551-voice.md) -->
<!-- codex gpt-5.6-sol, ctx-551rv-codex -->

The repair held technically: the behavioural red shows criteria 1–2 failing before the fix and all three passing after it (`red-record.md`), while the independent review accepted the public-check behaviour (`review.md`) and PM mapped every criterion to evidence (`pm-signoff.md`). The process failed before recovery: the facilitator combined green and helper test, then reviewed itself; `test-runs-ac332.md` shows that helper test could not establish a behavioural red. `task-force.md` and `slice.md` were reconstructed only after implementation, and `late-lines-ac332.md` records missing probes, cycle lines, and coach wakes.

Next stop-the-line repair should have a lightweight pre-green gate: record the kickoff and slice, assign distinct red/green/review seats, and capture a behavioural red before implementation. The intended outcome is less remedial governance without slowing the repair; observe it afterward through pre-fix timestamps for those records, a failing public-behaviour test, and different author/reviewer identities.

- Add and trial the pre-green repair gate — a new card
- Keep the helper-level test alongside the behavioural suite — none: layered coverage is useful
- Preserve the retroactive labels on kickoff and slice — none: the record is already explicit

Keep my QA role: the 33-second independent review supplied the authorship separation the original run lacked, while the behavioural red and PM evidence carried the deeper proof.
