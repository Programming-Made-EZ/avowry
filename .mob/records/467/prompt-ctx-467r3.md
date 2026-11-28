# Card 467: the prompt sent to the test author seat ctx-467r3 (coach WARN AC-196)

Quoted exactly as the facilitator sent it to a fresh subagent context at about 19:22Z (after the probe of 19:22:11Z and the launch row); it holds the FILE WRITING paragraph word for word and no error text.

```
You are the test author of Avowry card 467, narrowing one guard test after a merge: claude sonnet, claude-sonnet-5-5, context ctx-467r3, fresh. Work ONLY in ~/projects/wt-467 (branch card-467, HEAD d04b357, main merged in). Read: ~/projects/phrase-lang/.mob/records/467/merge-finding.md (the finding and the decision), ~/projects/phrase-lang/.mob/records/467/slice.md (Note 1's bullet), tests/test_rerank_note_467.py (its runbook tests: test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet and test_every_other_runbook_line_is_unchanged) and docs/mob/STARTUP.md. Change ONLY tests/test_rerank_note_467.py.

SAFETY: never push any repository; no gh or network. FILE WRITING (the AC-139 rule): write and edit files only with your file-writing or edit tool. Never write or change a file through a shell string, a heredoc, sed, a python one-liner or any other shell command; if you catch yourself doing so, stop, restore the file with git checkout, redo the change with the edit tool, and say so in your record.

Task: narrow test_every_other_runbook_line_is_unchanged to section 5 of docs/mob/STARTUP.md (from the "## 5." heading up to the "## 6." heading): it must pin every line of section 5 other than Note 1's bullet, and must not pin any line outside section 5. Rename it to say so, keep its Given/When/Then comment accurate, and leave every other test unchanged. Prove it still guards: on SCRATCH COPIES of STARTUP.md in a temp folder (never the worktree), show that (a) removing Note 1's bullet, (b) changing another line of section 5, and (c) moving the bullet below the second bullet each make a runbook test fail, and that (d) adding a line to section 7 makes none fail. Then run `python -m unittest tests.test_rerank_note_467` on the worktree (38 OK), with times from `date -u`.

Commit ONLY tests/test_rerank_note_467.py on card-467: "Card 467 runbook guard narrowed to section 5 (claude-sonnet-5-5, ctx-467r3) after the merge finding; 38 of 38 OK; local commit only". No Co-Authored-By trailer. Then append a "## Runbook guard narrowed (ctx-467r3)" section to ~/projects/phrase-lang/.mob/records/467/red-record.md (do not commit it), with the four checks and their results, the run with times, the sha, and as its LAST line "Next: the gate on the merged tip, started by the facilitator after the coach's verdict (D296)."

Rules: no deletes outside your temp folder, `git -C ~/projects/wt-467 status --short` empty at the end, never open anything on a path containing holdouts-unsealed, never write a real home path or account name (write ~). Reply with the sha, the test count and the four check results.
```

Next: QA's non-author check of the narrowed guard on 35ae9a1, started by the facilitator after the coach's verdict on this record (AC-197).
