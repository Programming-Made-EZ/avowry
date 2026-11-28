# Card 467: the writing seats' prompts and the AC-139 rule (coach WARN AC-189; written 2026-11-28T18:44:00Z from date -u)

The facilitator sends each writing seat a prompt written in its own session; the prompts are not files of their own. The lines below are quoted exactly from the prompts as sent.

| Seat | Context | The file-writing line in its prompt |
|---|---|---|
| red (test author) | ctx-467r | Write files only with your file-writing tool, never through a shell string. |
| green (developer) | ctx-467g | Write files only with your file-writing or edit tool, never through a shell string. |
| boundary tests (test author) | ctx-467r2 | Write files only with your file-writing or edit tool, never through a shell string. |
| refactor (developer) | ctx-467f | Write files only with your file-writing or edit tool. |

Each prompt also carried the push-hold SAFETY paragraph (never push any repository; git calls confined to temporary repositories).

What happened: the red seat patched one line of its test file through a shell python snippet before correcting it with its edit tool (red-record.md); the refactor seat first applied its script edit through a shell heredoc, then restored the file with git checkout and redid every edit with its edit tool (green-record.md, Heredoc slip section). In both cases the committed file is the edit tool's. The refactor prompt's line did not say "never through a shell string" as the others did.

Change, from now on: every writing seat's prompt carries this paragraph word for word, and the facilitator checks it is present before sending:

"FILE WRITING (the AC-139 rule): write and edit files only with your file-writing or edit tool. Never write or change a file through a shell string, a heredoc, sed, a python one-liner or any other shell command; if you catch yourself doing so, stop, restore the file with git checkout, redo the change with the edit tool, and say so in your record."

The same paragraph is appended to step 7 of docs/process-wiki/rules/cycle-start.md and section 7 of docs/mob/STARTUP.md as the facilitator's duty.
