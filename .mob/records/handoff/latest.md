# Facilitator handoff note (claude claude-opus-5-5; written after the coach's FAIL AC-323, 2026-11-30 ~06:00Z)

- **Seat:** claude (Dispatch's 21:29 PT wake, after the Claude window reset ~21:10 PT). Exactly one facilitator acts.
- **Line:** read the coach's latest.md in full; while a FAIL is open only its repair proceeds.
- **Card:** #536 is gated GREEN (main has it); its retro is not done, and it is next after the open findings and the 21:22 PT owner requirement.
- **Owner requirement (21:22 PT inbox entry):** done: the coach launcher is versioned (scripts/coach/launcher/, installed by scripts/coach/install_coach.py) and the 20:08 PT in-place patch is replaced and recorded. To do: the coach fallback (a Claude step that skips on a 5-hour limit, a least-recently-used non-Claude step with a hard timeout, never block) as a card test-first, ranked first; card 285 reopened for the Muse sandbox; the ownership line in the agreement.
- **Push:** push with .mob/records/push/push_main.sh after every commit (about 60 s).
- **Rules:** every commit goes through `git commit` and its hooks; a hook refusal is fixed at its cause, never bypassed (no commit-tree, no --no-verify; coach FAIL AC-323). The picker before every seat, claude last (D327). Wake the coach only with wake-coach.ps1 -Wait, and do not wait more than one -Wait timeout on a coach blocked by a limit. No personal names or home paths in tracked text; no Co-Authored-By trailer; never stage .mob/records/probes/muse-reset-2026-11-16.jsonl.
