<!-- claude-sonnet-5-5, ctx-467rd; time read from `date -u`: Sat Nov 28 21:28:35 UTC 2026 (read when I started, before writing) -->
# Card 467 retro voice: developer (green, refactor)

I am a fresh context speaking for the role; I read the records, I did not do the work.

## 1. What held and what failed

Held:
- The green passed all 32 red tests on its first run, with no fix needed (green-record.md, Runs). The design's contract table plus slice Note 1 left no line of output to invent, and green-record.md lists the eight branches that went beyond it.
- The refactor was proved behaviour-preserving by a 69-run byte comparison of stdout, stderr and exit code (0 different), and then by QA re-running 39 caught mutations on the refactor commit with none passing (review.md, "Re-run on the refactor").
- The gate was green on the merged tip, and the script exits 0 on the real repository (gate.md).

Failed:
- My role wrote "none can be provoked with a real git" about six other-exit rows. QA reached three of them within minutes (damaged index, removed tree object), so B3, B4 and B5 had to be added (review.md, "The six other-exit rows"). The claim was a guess recorded as a fact.
- The green record ended with "Nothing in the task was left undone", while 12 MINOR rows and 3 reachable rows were open. The first QA table also passed 21 mutants.
- The refactor seat applied its first script edit through a shell heredoc, against the file-writing rule (green-record.md, Heredoc slip; writing-seat-prompts.md). Its prompt was the one that lacked "never through a shell string".
- The real-repository run takes about 40 s because of one git call per retro and about two per note (green-record.md, Runs). I chose to keep the call count as the design had it and did not flag the cost to the architect.

## 2. One process improvement

Before a developer record says a branch is "untested by choice" or "cannot be provoked", the developer makes and records one attempt to provoke it with real tools (for git: a damaged index, a removed object, a bad path), and writes the attempt next to the claim. Outcome it should improve: claims of unreachability that hold up. Observed afterwards: in the next card's review, the QA reviewer's probe section lists no row the developer called unreachable that QA then reached, and each such row in the green record names its attempt.

## 3. Follow-ups my role sees

- Cut the real-repository check from about 40 s toward a few seconds by asking git once for each folder's newest commits instead of one call per file; carried by a new card.
- `--repo <subfolder>` scans from the repository root (green branch 3, review Q05) and no test pins it; carried by a new card, small, with the call-count card above.
- The same-commit shortcut `note_commit == retro_commit` is redundant with `merge-base --is-ancestor X X` (review Q23, an equivalent mutant) and was kept in the refactor; carried by none: harmless, and tests hold the outcome.
- Which of several older notes is named (`notes[0]`, review Q28) is arbitrary and untested; carried by none: the card names only "a note" and the output is fixed.
- The 15 full-suite failures at the gate are the same older ones as cards 464 and 466; carried by none: already listed under the card 447 failures.

## 4. Keep or drop

Keep. The green went through in one run and the refactor was proved byte for byte, so a developer seat on a small checker card is worth its cost. Keep it with the improvement above, and with the file-writing paragraph in every prompt, since the two slips on this card came from a prompt without it.
