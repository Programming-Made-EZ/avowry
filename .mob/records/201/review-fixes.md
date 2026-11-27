SIGN-OFF

# Review of the fix commits f167c3a and 13c39c5 (agy gemini-3.8-flash-medium, ctx-201q4, reply-only; coach WARN AC-021; saved 2026-11-27T14:21:14Z from date -u)

The seat ran in a scratch folder outside the repository and used no tools. Its whole input was the prompt: both diffs, the INDEX summary, and the live-docs regex.

<details><summary>Prompt</summary>

````
You are a read-only review seat (agy, context ctx-201q4) for two small commits on Avowry's main branch. You did not write them. Use no tool and run no command; everything is below.

Commit f167c3a (author: the facilitator, claude opus): scripts/check-process-wiki.py requires a wiki page's first line to equal its INDEX summary (at most 200 characters). The INDEX row for rules/cycle-start says: "The facilitator cycle-start checklist: inbox, coach findings, fresh probes, staffing, locks, root causes, the cycle line."
```diff
@@ -1,3 +1,5 @@
+The facilitator cycle-start checklist: inbox, coach findings, fresh probes, staffing, locks, root causes, the cycle line.
+
 The facilitator's cycle-start checklist (owner rulings 2026-11-26; TEAM_WORKING_AGREEMENT.md, D287). Run it at the start of every cycle (a card kickoff, a red, green or refactor step, a review or fix round, a process change) before any seat is used.
 
 1. Read the inbox: `python <mob-defaults>/inbox_open.py %USERPROFILE%/.mob-inbox/avowry.md`. Acknowledge and apply every OPEN OWNER RULING before going on. If any COACH FINDING is OPEN, stop the line (no next cycle, push, train, Done or kickoff) and answer it in the inbox or the card record; never edit a finding.
```

Commit 13c39c5 (author: seat ctx-201x1, claude sonnet): tests/test_live_docs_266.py forbids the language's old name in live docs (regex \bPhrase\b|Phrase[A-Za-z]|phrase[-_][A-Za-z]). Card 201 had added this README line.
```diff
@@ -26,4 +26,4 @@ Compare like-for-like rows using the prompt hash and suite version. Pass rate sh
 
 The self-check's repeated deterministic runs establish the harness noise floor. It should report zero change in pass rate, attempts, and tokens. If the self-check varies, treat model comparisons as untrustworthy until the harness is fixed. Real-model variation above that floor may still require repeated runs before attributing a change to Avowry.
 
-Sealed holdout task file hashes live in `holdout-hashes.txt` under **baseline 1** (the Phrase-language holdouts of D36) and **baseline 2** (converted Avowry holdout format). Every holdout benchmark result recorded so far is baseline 1. Baseline 1 rows and baseline 2 rows are never compared with each other.
+Sealed holdout task file hashes live in `holdout-hashes.txt` under **baseline 1** (the holdouts in the old language format of D36) and **baseline 2** (converted Avowry holdout format). Every holdout benchmark result recorded so far is baseline 1. Baseline 1 rows and baseline 2 rows are never compared with each other.
```

Check each: is it correct, does it keep the meaning, does it avoid the rule it fixes without breaking another (a line of 200 characters or fewer; no old name)? Reply as Markdown: first line exactly SIGN-OFF or CHANGES, then one short finding list per commit, each BLOCKING or MINOR.
````

</details>


### Commit `f167c3a`
- **None (No BLOCKING or MINOR findings)**:
  - **Correctness & Meaning**: Line 1 exactly matches the INDEX summary for `rules/cycle-start`, preserving the existing page body below it.
  - **Rule compliance**: At 121 characters, line 1 is well within the 200-character limit required by `scripts/check-process-wiki.py`, and it introduces no occurrences of the forbidden old name.

### Commit `13c39c5`
- **None (No BLOCKING or MINOR findings)**:
  - **Correctness & Meaning**: Rephrasing to `(the holdouts in the old language format of D36)` fully preserves the technical distinction between baseline 1 and baseline 2 holdout formats.
  - **Rule compliance**: Eliminates `Phrase-language` (satisfying `tests/test_live_docs_266.py` and the regex `\bPhrase\b|Phrase[A-Za-z]|phrase[-_][A-Za-z]`) without introducing any rule violations.
