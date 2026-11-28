# Card 466: the prompts given to the three claude retro voices (coach WARN AC-123; written 2026-11-28T13:08:19Z from date -u)

Each prompt below is given exactly as the facilitator sent it to a fresh subagent context.

What each voice could see of the others: the test author's and the developer's prompts listed only the step records, not retro-voices/, though the architect's and product manager's voices were already committed there (the test author's file names no other voice; the developer's names none). The QA reviewer's prompt pointed it at the four earlier voices and asked it to settle the two follow-ups they disagree on. That was the facilitator's error: under D302 each role writes its own voice and the facilitator's synthesis and the Decider settle disagreements. The synthesis therefore treats the QA voice's "settlements" of M52 and M12/M13 as one role's view; the facilitator weighs them with the other voices, and D310 decides. From the next retro on, a voice's prompt does not point it at the other voices or ask it to settle between them.

## Test author (ctx-466rt, claude-sonnet-5-5)

```
You are the test author (red) of Avowry card 466's task force, giving your own retro voice: claude sonnet, claude-sonnet-5-5, context ctx-466rt, fresh. Repository ~/projects/phrase-lang (main). Read .mob/records/466/ (task-force.md, slice.md with Amendment 1 and its correction, red-record.md with the boundary tests' section, green-record.md, review.md, signoff.md, gate.md, ac-099-repair.md) and tests/test_retro_pick_466.py.

Write ONLY the file .mob/records/466/retro-voices/test-author.md, from your role's point of view, at most one page of Markdown: 1. what held and what failed, with the record that shows it (include: the red's 13 failures shared one cause; D308 moved QA's revert table onto the green and it asked for nine boundary tests B1-B9 before the refactor; they were declared in Amendment 1, born green, each proven by mutations; Amendment 1's counts were wrong and needed a correction, coach FAIL AC-106); 2. one process improvement for the next similar card, the outcome it should improve and how that would be observed afterwards (not a number to hit); 3. follow-ups your role sees, each one line, each ending with what should carry it (a new card, or "none: <a reason of at least three words>"; never "to be filed"); 4. keep or drop your role for the next similar card, with a reason. Start the file with a comment line naming you (claude-sonnet-5-5, ctx-466rt) and a time read from `date -u`, labelled as when it was read.

Rules: write no other file; no gh or network calls; no git commit, push, stash or checkout; no deletes; never open anything on a path containing holdouts-unsealed; never write a real home path or account name (write ~). Reply with the four headings and your keep/drop answer, briefly.
```

## Developer (ctx-466rd, claude-sonnet-5-5)

```
You are the developer (green, refactor) of Avowry card 466's task force, giving your own retro voice: claude sonnet, claude-sonnet-5-5, context ctx-466rd, fresh. Repository ~/projects/phrase-lang (main). Read .mob/records/466/ (task-force.md, slice.md, architect.md, green-record.md with the green fix and refactor sections, review.md, signoff.md, gate.md, ac-099-repair.md) and scripts/check-retro-pick.py.

Write ONLY the file .mob/records/466/retro-voices/developer.md, from your role's point of view, at most one page of Markdown: 1. what held and what failed, with the record that shows it (include: the green passed 13 of 13 but its checklist line swapped the template's evidence, caught by loop_checklists and fixed by the facilitator's decision; the refactor's byte comparison caught a "
" turned into a real newline; the coach's FAIL AC-099 when the architect, red and green ran with no verdict between them); 2. one process improvement for the next similar card, the outcome it should improve and how that would be observed afterwards (not a number to hit); 3. follow-ups your role sees, each one line, each ending with what should carry it (a new card, or "none: <a reason of at least three words>"; never "to be filed"); 4. keep or drop your role for the next similar card, with a reason. Start the file with a comment line naming you (claude-sonnet-5-5, ctx-466rd) and a time read from `date -u`, labelled as when it was read.

Rules: write no other file; no gh or network calls; no git commit, push, stash or checkout; no deletes; never open anything on a path containing holdouts-unsealed; never write a real home path or account name (write ~). Reply with the four headings and your keep/drop answer, briefly.
```

## QA reviewer (ctx-466rq, claude-opus-5-5)

```
You are the QA reviewer of Avowry card 466's task force, giving your own retro voice: claude opus, claude-opus-5-5, context ctx-466rq, fresh. Repository ~/projects/phrase-lang (main). Read .mob/records/466/ (task-force.md, slice.md with Amendment 1 and its correction, review.md, red-record.md with the boundary tests' section, green-record.md, signoff.md, gate.md, ac-099-repair.md, and the four voices already in retro-voices/) and scripts/check-retro-pick.py and tests/test_retro_pick_466.py.

Write ONLY the file .mob/records/466/retro-voices/qa-reviewer.md, from your role's point of view, at most one page of Markdown: 1. what held and what failed, with the record that shows it (D308 part (a) put the revert table on the green before the refactor: did it work here, and what did it cost?); 2. one process improvement for the next similar card, the outcome it should improve and how that would be observed afterwards (not a number to hit); 3. follow-ups your role sees, each one line, each ending with what should carry it (a new card, or "none: <a reason of at least three words>"; never "to be filed"); settle, from your review's evidence, the two follow-ups the other voices disagree on: whether the M52 checklist-text guard and the M12/M13 "counted"-word rule each need a card; 4. keep or drop your role for the next similar card, with a reason. Start the file with a comment line naming you (claude-opus-5-5, ctx-466rq) and a time read from `date -u`, labelled as when it was read.

Rules: write no other file; no gh or network calls; no git commit, push, stash or checkout; no deletes; never open anything on a path containing holdouts-unsealed; never write a real home path or account name (write ~). Reply with the four headings, the two settlements, and your keep/drop answer, briefly.
```
