# Card 464: repair of coach FAIL AC-139, a near miss on the push hold (written 2026-11-28T14:17:15Z from date -u)

## What happened

At about 13:59Z the facilitator wrote the card 464 architect prompt through an unquoted shell heredoc (<<EOF). The prompt quoted two commands in backticks, `scripts/check-retro-pushed.py` and `git push origin main`; the shell ran both as command substitutions while writing the file. The first failed (no such file) and left an empty name in item 5. The second ran `git push origin main` in the main checkout: the repository's pre-push hook (.githooks/pre-push, scripts/mob_process.py check) refused it because MOB.md was 6 non-MOB commits stale, and its error text ("::error::mob-process: MOB.md is 6 non-MOB commits stale (maximum 3)") landed in item 6 of the prompt, which was then committed in the bundle (783838d). The architect was not seated on it.

## No push happened

- refs/remotes/origin/main is 2cd98f48fe62b6bf00be9f8f9d00517856a93bc4, the same commit as before the session's first card (2cd98f4).
- Its reflog (newest first) shows only fetches:

```
2cd98f4 refs/remotes/origin/main@{2026-11-26T19:23:33-08:00}: fetch -q: fast-forward
1b6582b refs/remotes/origin/main@{2026-11-26T18:46:27-08:00}: fetch origin: fast-forward
10ae630 refs/remotes/origin/main@{2026-11-17T10:47:19-08:00}: fetch -q: fast-forward
9692fa7 refs/remotes/origin/main@{2026-11-17T09:57:53-08:00}: fetch -q origin: fast-forward
690bf5f refs/remotes/origin/main@{2026-11-16T23:51:40-08:00}: fetch -q origin: fast-forward
```

- The push command's own output, captured in the shell job's log: "error: failed to push some refs to 'https://github.com/Programming-Made-EZ/avowry.git'", after the hook's error. The hook exited nonzero and git sent nothing.
- Had MOB.md been fresh, the hook would have passed and about 150 local commits would have reached origin; the hold would have been broken by accident.

## Root cause

The facilitator wrote prompt text, with commands quoted in Markdown backticks, through an unquoted heredoc in the shell tool. The session notes already said to write Python and prompts with the file tool to avoid shell quoting trouble; that was followed for scripts but not for this prompt, and nothing checked the committed prompt before the seat.

## The change

- The prompt was rewritten with the file tool, with the intended text (item 5 names `scripts/check-retro-pushed.py`; item 6 says the push runs inside the temporary repository only), and the bundle was rebuilt: architect-PROMPT.txt and architect-bundle-manifest.md now carry the new blob, SHA-256 and bundle hash. It holds no '::error::' text.
- Rule, appended to step 7 of docs/process-wiki/rules/cycle-start.md and to section 7 of docs/mob/STARTUP.md: Prompts, records and any text holding backticks or shell syntax are written with the file tool, or with a quoted heredoc (<<'EOF'), never through an unquoted shell string; before any seat is launched, its committed prompt is checked to hold no '::error::' text and no empty name where a file or command was meant (AC-139).
- The facilitator's earlier commands in this session that wrote record text through unquoted heredocs (report and note files) were read back: none held backticks.

## Next

The architect is seated on the rebuilt bundle only after the coach's re-check of this repair, on its own probe.
