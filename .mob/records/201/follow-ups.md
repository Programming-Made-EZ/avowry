
## From review round 3 (review-3.md, 2026-11-27T11:04:32Z)
- Finding 1 (test gap): no test pins a heading or a fence at end of file with no newline, or a heading or fence line ending in a lone CR; two broken converters still pass the 16 subtests. To file as a board card at the retro.
- Finding 2 (an older gap, also in 41e7220): a closing fence indented 1 to 3 spaces, or with four or more backticks, does not close a phrase fence. The real files are unaffected (recorded counts and hashes). To file as a board card at the retro.

## From the merged-main gate (gate.md)
- The full Python suite has 15 failures that predate card 201: test_live_docs_266 (HANDOFF.md:32 and :40 unexpected, stale HANDOFF pins, no "Card 266 green 1" commit in history) and test_rename_196 and 197 (row-count snapshots of 284 and 317 against 344 and 1583 today, and old-path lists). To file as a board card at the retro.
- The gate procedure does not rebuild src/Avowry.Cli before `dotnet test`, so a checkout whose CLI build is older than its sources fails every CLI test (132 on main). To file as a board card at the retro (gate step: `dotnet build src/Avowry.Cli` first, or the tests build it).
