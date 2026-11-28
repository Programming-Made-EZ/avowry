<!-- claude-sonnet-5-5, ctx-464rt; time 2026-11-28T16:25:18Z, read from `date -u` when I began -->

# Card 464 retro voice: test author (red)

## 1. What held and what failed

Held:
- The red was real. red-record.md: 18 tests, all 18 failing at 14:29:37Z for the stated reason (no script, no checklist line), after clean baselines. Safety held too: every git call stayed inside a temporary directory and the only push was to a local bare origin (red-record.md, Safety).
- The tests were strong against mutation. review.md ran 73 mutations on the green; 59 were caught, 10 survived and 4 were minor. The gate (gate.md) was green on the card's own tests, and the push-hold exit 1 on the four real retros was the expected live behavior.
- The boundary table (D310 b) paid off: Note 1 and slice Amendment 1 turned spec gaps into tests B1 to B3.

Failed:
- My first 18 tests let 10 mutations survive (M10, M11, M12, M18, M30, M50, M51, M56, M57, M62; review.md, "covered by new tests"). I wrote tests for the reasons the design listed, not for what git can return beyond 0 and 1, for which date source wins, or for how the default root is derived. The QA seat found them, not me. B1 to B3 (red-record.md, ctx-464r2) closed all ten, and the re-run found none left.
- The 18 tests assumed output shapes (the commit shown for no-origin, stdout versus stderr) that Note 1 only settled later. The assumptions were written down, but only after the fact.
- Not a test failure, but it hit the card: ac-139-repair.md, the prompt written through an unquoted heredoc that ran `git push`. My tests did not cause it, though they were what the push guard was built around.

## 2. One process improvement

Before the red is handed over, I run my own mutation pass over the code the design implies. That means each branch, exit code, output stream, default and ordering the design names, and each value an external tool can return outside the happy pair. The outcome it should improve is surviving mutants at the QA seat. It would be seen in review.md: the first revert table should list few or no "passed all" rows that need new tests, and no separate boundary-test round (r2) should be needed. If one is still needed, the table will show which boundary class I missed.

## 3. Follow-ups my role sees

- The four MINOR mutants (M05, M23, M25, M39) pass the suite and were accepted: a git log failure, `origin` matched as a token, the short ref name, and a relative path in the pushed line. Carry: none: each is behavior-neutral by the sign-off's own reasoning.
- No-argument mode prints absolute paths that include the account's home folder (gate.md). No test pins path display. Carry: a new card.
- The gate's full Python suite has 15 failures from card 447, and loop_checklists has 5 decider.md problems, both unrelated to this card. Carry: a new card.
- A test that reads the script's source for "fetch" and "gh" is a text scan and can be fooled. The GIT_TRACE test covers runtime. Carry: none: the runtime test already covers the real risk.
- The retro-voice checks for pushed retros only see what is committed locally. Carry: none: that is the card's accepted scope.

## 4. Keep or drop

Keep. The red was needed to make the acceptance criteria executable, and the QA table showed my tests caught 59 of 73 first-pass mutations. But the role should keep the mutation pass from item 2 inside its own work, so the boundary round is not left to a second seating.
