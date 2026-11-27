# Heavy-lock breach: qwen seats ran without Avowry's heavy lock (coach finding AC-012; written 2026-11-27 time not recorded; committed 10:05:23Z)

## What happened
- D288's qa voter, qwen (qwen3.6-35b-a3b), was launched at 09:56:18Z and ran until 10:01:26Z, inside baccaratsim's heavy lock (heavy-baccaratsim.lock written 09:55:58Z, OWNER "baccaratsim S2 batch gate 42a"). A qwen model load is a heavy run.
- The facilitator took no heavy-avowry.lock for that seat, nor for the qwen seats of D287's three ballot runs (04:18:54Z to 04:35:15Z), and did not re-check the other mobs' locks between the 09:54:40Z cycle-start probe (no lock held then) and the vote.

## Root cause
1. Tooling gap (mob-defaults): probe_all.py checks every heavy-*.lock by PID through local_driver.heavy_run_reason, but qwen_reply.py, which the Decider uses to probe and launch a qwen seat, checks only local_driver.gate_busy (the repository's own .mob/gate.lock and a running dotnet test). It never reads ~/.mob-locks/heavy-*.lock. So the ballot probe at 09:56:17Z reported "gate idle, no other local model loaded" although baccaratsim's lock had been taken 19 seconds earlier.
2. Procedure gap (facilitator): Avowry's rule is that every heavy run takes Avowry's own lock after checking the other mobs' locks by PID. The facilitator treated a Decider vote as light work and did not wrap its qwen seat in the lock; the cycle-start checklist's step 5 (heavy runs) was not applied to the vote.

## Repair (proposed; not yet made: the line is stopped on AC-012)
- Facilitator procedure, from now on: a Decider run or any seat that uses qwen is a heavy run. Immediately before it, the other mobs' heavy-*.lock files are checked by PID; if one is live, the qwen role is not seated (another healthy service takes it, or the run waits); otherwise heavy-avowry.lock is taken (holding the facilitator's own PID and the UTC time) and released when the run ends, and both lock lines go in the run's record.
- Tooling, test-first, in mob-defaults (to be done only with Dispatch's OK, since mob-defaults is shared and baccaratsim is active there): qwen_reply.py's gate check also calls local_driver.heavy_run_reason, so a qwen probe or seat refuses (exit 75, "gate busy: <lock>") while another mob's live heavy lock exists; a failing test with a planted live heavy-*.lock first.
- Logged as item 4 in .mob/records/process/mob-defaults-planned.md.

## D288's vote
Two of D288's three counted votes (agy, architect and dev) were seated without a heavy run; the qwen qa vote ran inside baccaratsim's lock. Whether D288 stands, or is re-voted with the lock held, is the mob's call; the facilitator proposes a re-vote of D288 under the repaired procedure once the line restarts, with D288's text unchanged in the meantime.
