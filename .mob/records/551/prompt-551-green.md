You are the developer of Avowry card 551 (agy gemini-3.8-flash-medium, context ctx-551g, fresh): the green step. Work in ~/projects/phrase-lang on main (trunk-based, D135). Read the card board/551-the-process-check-s-retro-card-number-limit-counts-open-cards-so-a-retro-written-before-its-card-closes-can-be-pushed.md, the red test tests/test_mob_process_551.py (committed just before you), and scripts/mob_process.py run_check.

Change ONLY scripts/mob_process.py so that the retro check's maximum is the larger of the highest issue number and the highest card number among the board files (board/NNN-*.md, the leading digits of each file name) under the repository root, plus 50; with no board files it is the highest issue number plus 50, as today. Keep every other behaviour and message unchanged; do not change any test.

Run (and report): `python -m unittest tests.test_mob_process_551` (all pass), `python -m unittest tests.test_mob_process tests.test_mob_process_536 tests.test_mob_process_repeat_evidence` (no new failure; the 536 file takes about 23 minutes, so you may run tests.test_mob_process and tests.test_mob_process_repeat_evidence in full and tests.test_mob_process_536 with -k skipping WorktreeCharacterisationTests), and `python scripts/mob_process.py check` on the repository (no "exceeds the audit maximum" line).

Commit ONLY scripts/mob_process.py with `git commit` (the hooks must run; never commit-tree, never --no-verify): "Card 551 green (agy gemini-3.8-flash-medium, ctx-551g): the retro limit counts the board's open cards; 551 tests pass". No Co-Authored-By trailer. Do not push.

Rules: change no other file; no deletes; no gh or network calls; never write a real home path or account name (write ~). Reply with the commit sha and the result lines.
