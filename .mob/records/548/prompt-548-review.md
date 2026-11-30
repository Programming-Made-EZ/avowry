You are the non-author reviewer of Avowry card 548 (agy gemini-3.8-flash-medium, context ctx-548q, fresh, read-only plan mode). The author of the red/green/fixes was the muse facilitator; this grok session is the current facilitator and must not review its own apply commit. Work read-only in ~/projects/phrase-lang.

Read:
- the card body (issue 548 / board/548-*.md)
- .mob/records/548/slice.md and task-force.md
- tests/test_coach_fallback.py
- scripts/coach/coach_fallback.py
- scripts/coach/launcher/wake-coach.ps1
- git log --oneline 323180f^..HEAD -- scripts/coach tests/test_coach_fallback.py

Judge the three acceptance criteria:
1. An account-wide 5-hour/weekly limit goes straight to the LRU non-Claude coach (no sonnet), writes a coach launch row, and latest.md names the service and model. A live Claude copy that starts already blocked, with no 'limit' in launch stdout, must also fall back (should_run_fallback). extract_fenced must apply the real audit, not a git-diff of our tests (skip +## headings; recognize ## `latest.md`).
2. A model-specific limit tries claude-sonnet-5-5 first.
3. A hung candidate is stopped by PID at the timeout; no candidate exits 3 with a reason ("not a FAIL"); inbox-pending is flushed by the unsandboxed wrapper.

Reply ONLY with your verdict as Markdown: first line exactly ACCEPT, DENY or CHALLENGE; then one line of reason; then any findings, each one line with what should carry it (a fix in this card, a new card, or "none: <reason>"). Start with a comment line naming you (SERVICE, ctx-548q).

Rules: change no file; no git commands that change anything; no deletes; no gh or network calls; never write a real home path or account name (write ~ or %USERPROFILE%).

FILE WRITING (the AC-139 rule): write and edit files only with your file-writing or edit tool. Never write or change a file through a shell string, a heredoc, sed, a python one-liner or any other shell command; if you catch yourself doing so, stop, restore the file with git checkout, redo the change with the edit tool, and say so in your record. This review is read-only: write nothing.
