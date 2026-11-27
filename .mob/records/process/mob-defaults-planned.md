# Planned mob-defaults improvements (logged by Avowry's facilitator; mob-defaults NOT edited)

Logged under the 2026-11-26 19:58 PT owner ruling (find the root cause, try a fix, report). Each is a planned improvement only, to be built test-first as a mob-defaults change when the line restarts and no other mob is changing those files; none has been made.

## 1. cursor_reply.py reads a generic CURSOR_AGENT variable as the agent path (found 2026-11-27 02:47Z)
- Problem: cursor-agent probes and Decider seats fail with "setup error: missing ['1']".
- Root cause: this Claude Code session exports CURSOR_AGENT=1, and cursor_reply.py takes `os.environ.get("CURSOR_AGENT") or DEFAULT_AGENT` as the path of cursor-agent.cmd, so the path is "1".
- Workaround in use: every Avowry cursor probe and seat runs with the variable unset (`env -u CURSOR_AGENT ...`); cursor then probes ok.
- Proposed lasting fix, test-first: cursor_reply.py ignores a CURSOR_AGENT value that is not an existing file (falling back to the default), or reads a namespaced variable such as MOB_CURSOR_AGENT; a failing test with CURSOR_AGENT=1 first.

## 2. decider.py still applies the "Claude on its own least-recently-used turn" rotation rule (D164) (found 2026-11-27 04:22Z)
- Problem: D287's vote with Claude voters was refused: "a Claude seat starts on its own least-recently-used turn. Seat it on grok instead."
- Root cause: judged_voters and check_voters (decider.py about lines 280-305, through card 208's CardRun.check_seat) seat Claude only after every other healthy service has waited less. The 2026-11-26 18:48 PT owner ruling made Claude an equal driver, and the 18:52 PT ruling caps grok and cursor-agent at one non-primary fallback seat per card; the tool pushes toward the capped services.
- Workaround in use: D287 voted with agy and qwen only.
- Proposed lasting fix, test-first: the rotation treats Claude like every other driver (no separate last turn) and prefers claude, agy, codex and qwen over grok and cursor-agent, with the cap enforced; a failing test reproducing this refusal first.

## 3. decider.py launches two qwen roles back to back, so the second always fails (found 2026-11-27 04:25Z)
- Problem: with two qwen roles in one vote, one fails every time with "rc 5: another local model is loaded; one at a time" (two runs, d287-ballots and d287-ballots-2).
- Root cause: the local qwen server holds one model slot; the second qwen seat starts before the first one's model is unloaded.
- Workaround in use: at most one qwen role per vote (D287 passed with d287-ballots-3).
- Proposed lasting fix, test-first: the Decider runs a service's roles serially and waits for the local model slot to free (or reuses one loaded model for both roles).

## 4. qwen_reply.py ignores other mobs' heavy locks (found 2026-11-27 10:12Z; coach finding AC-012)
- Problem: a qwen Decider seat (D288 qa) launched at 09:56:18Z inside baccaratsim's heavy lock; the ballot probe said "gate idle".
- Root cause: qwen_reply.py's gate check calls only local_driver.gate_busy (the repository's .mob/gate.lock and dotnet test processes); it never reads ~/.mob-locks/heavy-*.lock, which probe_all.py does read through local_driver.heavy_run_reason.
- Workaround in use: the facilitator treats any qwen seat as a heavy run: it checks the other mobs' locks by PID immediately before, skips qwen while one is live, and otherwise takes and releases heavy-avowry.lock around the run.
- Proposed lasting fix, test-first: qwen_reply.py also calls local_driver.heavy_run_reason and refuses (exit 75) while another mob's live heavy lock exists; a failing test with a planted live heavy-*.lock first.
