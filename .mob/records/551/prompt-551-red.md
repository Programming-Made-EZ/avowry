You are the test author of Avowry card 551 (grok grok-4.6, context ctx-551r, fresh): the red step. Work in ~/projects/phrase-lang on main (trunk-based, D135). Read the card board/551-the-process-check-s-retro-card-number-limit-counts-open-cards-so-a-retro-written-before-its-card-closes-can-be-pushed.md, then scripts/mob_process.py (run_check, where `maximum = max((item["number"] for item in issues), default=0) + 50` is set, and retro_cards) and tests/test_mob_process.py (how run_check is called with an issues list and a fake git in a temporary repository).

Write ONE new file, tests/test_mob_process_551.py, with one test per acceptance criterion (each with a Given/When/Then comment naming the criterion), using a temporary directory with docs/retros/ and board/ and calling run_check (or retro_cards and the maximum the way run_check computes it) with closed issues up to 467:
1. a board file board/536-some-card.md and a retro whose Cards line is 536: no line containing "exceeds the audit maximum" for it;
2. closed issues up to 467 and a highest board file board/548-x.md: a retro naming 598 passes and one naming 599 gives exactly "Cards number 599 exceeds the audit maximum 598";
3. an empty board folder: the limit is the highest closed issue plus 50 (a retro naming 517 passes, 518 gives "exceeds the audit maximum 517").
Run `python -m unittest tests.test_mob_process_551`: tests 1 and 2 must FAIL on today's code (state the failure lines); test 3 passes today and pins today's behaviour.

Commit ONLY that file with `git commit` (the hooks must run; never commit-tree, never --no-verify): "Card 551 red (grok grok-4.6, ctx-551r): the retro limit counts open cards; criteria 1 and 2 fail on today's code, 3 pins today". No Co-Authored-By trailer. Do not push.

Rules: change no other file; no deletes; no gh or network calls; never write a real home path or account name (write ~). Reply with the commit sha and the test run's result lines.
