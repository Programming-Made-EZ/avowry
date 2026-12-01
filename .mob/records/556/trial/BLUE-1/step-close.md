# BLUE-1b step close (criterion 1 replacement, AC-358/CC-016)

- **Seats:** grok navigator (ctx-556-BLUE-1b-grok), copilot driver (ctx-556-BLUE-1b-copilot), codex QA observer (ctx-556-BLUE-1b-codex), cursor product-manager observer (ctx-556-BLUE-1b-cursor). Developer is not the grok facilitator.
- **Probe:** 2026-12-01T03:45:14Z committed under `.mob/records/probes/2026-12-01.jsonl` in 19a2209, after the cycle-404 verdict at 03:45:00Z.
- **Launch rows:** four `ctx-556-BLUE-1b-*` rows with `probe_taken_at` 03:45:14Z committed in 19a2209 at 03:47Z before any BLUE-1b process started. `check-seat-launch.py` ok ×4; `check-seat-started-after-launch-commit.py` reported `not started` ×4 on that commit.
- **Process starts:** navigator 03:48:43Z, driver 03:51:36Z, cursor observer 03:55:05Z, codex observer 03:55:59Z. All after 19a2209.
- **Picker:** driver `--write --exclude grok,claude,agy,qwen,muse` PICK copilot. Others `--exclude copilot,claude,agy,qwen,muse` PICK grok,codex,cursor.
- **Wall-clock (runs.txt):** navigator 170s, driver 187s, observer1 20s, observer2 37s.
- **Verdicts:** codex ACCEPT (empty staged diff; no-refactor reason); cursor ACCEPT (criterion 1 consumer outcome intact). No DENY.
- **Proof:** navigator: no refactor of C1's least change. Driver staged nothing. Facilitator re-run `python -m unittest tests.test_mob_process tests.test_mob_process_551_behaviour tests.test_mob_process_556` — 94 tests OK in 130.518s. Live-review trailer on the step commit.
- **AC-357:** `scripts/check-coach-ledger.py` GREEN in 19a2209; live salvage of `%USERPROFILE%/.mob-coach/avowry/findings.json` (355 rows, AC-001..AC-359, pending `[]`, open FAILs AC-357, AC-358, AC-359 until the coach re-checks).
- **Next:** remaining D335 for criterion 2 if still owed, then criterion 3 BLUE if owed, then card 551 trail with interrupts:536. Do not push while open FAILs remain.
