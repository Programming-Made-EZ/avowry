# Card 467: the prompt for the test author seat ctx-467r4 (the position fix asked by the QA re-check; coach WARN AC-199)

Committed before the seat is launched; sent exactly as below.

```
You are the test author of Avowry card 467, fixing the runbook position test: claude sonnet, claude-sonnet-5-5, context ctx-467r4, fresh. Work ONLY in ~/projects/wt-467 (branch card-467, HEAD 35ae9a1). Read: the last section of ~/projects/phrase-lang/.mob/records/467/review.md ("Re-check of the narrowed runbook guard (35ae9a1)": rows R01 to R18 and the fix asked for), the "Runbook guard narrowed" section of ~/projects/phrase-lang/.mob/records/467/red-record.md, tests/test_rerank_note_467.py and docs/mob/STARTUP.md. Change ONLY tests/test_rerank_note_467.py.

SAFETY: never push any repository; no gh or network. FILE WRITING (the AC-139 rule): write and edit files only with your file-writing or edit tool. Never write or change a file through a shell string, a heredoc, sed, a python one-liner or any other shell command; if you catch yourself doing so, stop, restore the file with git checkout, redo the change with the edit tool, and say so in your record.

Task: make test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet find the first bullet of section 5 relative to the "## 5. The loop" heading instead of the absolute index FIRST_BULLET_OF_SECTION_5_INDEX = 27, keeping its Given/When/Then comment accurate and leaving every other test unchanged. Prove it on SCRATCH COPIES of STARTUP.md in a temp folder (never the worktree): R15 (a line added at the end of section 4) and R18 (a line deleted from section 1) must now make no runbook test fail, and R03, R11, R12 and R17 from the review's table must still fail as recorded there. Then run `python -m unittest tests.test_rerank_note_467` on the worktree (38 OK), with times from `date -u`.

Commit ONLY tests/test_rerank_note_467.py on card-467: "Card 467 runbook position test made relative to the section 5 heading (claude-sonnet-5-5, ctx-467r4), after the QA re-check; 38 of 38 OK; local commit only". No Co-Authored-By trailer. Then append a "## Position test fixed (ctx-467r4)" section to ~/projects/phrase-lang/.mob/records/467/red-record.md (do not commit it), with the six checks and their results, the run with times, the sha, and as its LAST line "Next: QA's check of the position fix, then the product manager's notice, then the gate, started by the facilitator after the coach's verdict (D296)."

Rules: no deletes outside your temp folder, `git -C ~/projects/wt-467 status --short` empty at the end, never open anything on a path containing holdouts-unsealed, never write a real home path or account name (write ~). Reply with the sha, the test count and the six check results.
```
