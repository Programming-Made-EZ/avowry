# D294: file the 16 follow-up cards and place them in the Rank order

Proposer: the facilitator, at card 201's retro, under D291 and the owner ruling of 2026-11-27 08:48 PT part (a) (file the stranded follow-ups of retros 165, 169, 171 and 172 as cards and re-rank). A re-rank is a board decision that needs a passed Decider (scripts/board/rerank.py).

The drafting seat (claude sonnet, ctx-201c1) read the follow-up sections of the card 165, 169, 171 and 172 retros and card 201's follow-ups, reviews and slice: 38 items, of which 28 become 16 new cards, 1 is covered by the existing card #347, and 9 need no work, each with its reason. The drafts are committed under .mob/records/201/card-drafts/ (54acbc0), and each passes scripts/check-story-persona.py. The ledger follows in full.

## The proposal
1. File the 16 drafts with scripts/board/new_card.py --apply, one at a time in number order, so each becomes an issue and a board item with Status Ready. If GitHub assigns an issue number that differs from the draft's number, the card takes GitHub's number, the record maps draft number to issue number, and later drafts' Depends on lines are corrected to the real numbers before they are filed.
2. Place the new cards with scripts/board/rerank.py exactly as the ledger's "Proposed rank" section says (after 177: 446, 447; after 144: 450, 448, 449; after 357: 452, 457, 458, 451; after 373: 456, 460, 459, 453; after 444: 461, 454, 455), with the real issue numbers.
3. Refresh the board archive (scripts/board/generate_archive.py --apply) and commit a re-rank record under .mob/records with the mapping, the rerank.py output and a top-5 Ready snapshot read from the live board after the re-rank.

## The ledger
# Card 201 retro: ledger of stranded follow-ups

Written 2026-11-27 17:36Z (read from `date -u`) by the card-drafting seat (claude sonnet, claude-sonnet-5-5, ctx-201c1), under D291 and the owner ruling of 2026-11-27 08:48 PT ("file the stranded retro follow-ups as cards"). Nothing in the repository was changed; the drafts are in this folder.

Method: every follow-up item in the four retros (cards 165, 169, 171, 172), card 201's `follow-ups.md`, `review-3.md` (findings 1 and 2), `review-2.md` (findings 2, 3 and the git-error note of 4) and `slice.md` (named limits) was checked against the generated archive `board/` and `READY-BY-RANK.txt`, and against main (HEAD fc58024) to see whether it still holds. Caveats: the local archive stops at card 435 (cards 436 to 445 are not in it); cards 196, 197 and 266 read Ready in the archive but are not on the live Ready list, and 338 is a Draft that covers only the line-156 guard, so none of them was taken as covering an item here.

Summary counts: 38 items. New card: 28 (in 16 cards, 446 to 461). Covered by an existing card: 1. None: 9.

## Ledger

| # | Source file and item | Outcome |
|---|---|---|
| 1 | `docs/retros/card-165-2026-11-17.md`, F5 (declaration line rule written twice) | new card 453 |
| 2 | card-165 retro, F7 (one pool work item per failure; bounded dispatch) | new card 454 |
| 3 | card-165 retro, an effect named `AvowryFailureObserver` gives a C# error, not AV341 | new card 451 |
| 4 | card-165 retro, `.mob/records/165/review-2.md` R2-1 (empty switch, CS1522) | new card 452 |
| 5 | review-2.md (card 165) R2-2 (per-code theory treats every endpoint failure as declared) | new card 452 |
| 6 | review-2.md (card 165) R2-3 (TRACEABILITY "only declared failure codes") | new card 455 |
| 7 | card-165 retro, the step id is not secret | none: documented behaviour; TRACEABILITY.md already says it and the retro lists it as documented |
| 8 | `docs/retros/card-169-2026-11-17.md`, review-2 minor 1 (the non-trivial-scan check looks at all of `Program.cs`) | new card 456 |
| 9 | card-169 retro, review-2 minor 2 (helper list kept by hand, one plant) | new card 456 |
| 10 | card-169 retro, review-2 minor 3 (`Min(`/`Max(` match `Math.Min`/`Math.Max`) | new card 456 |
| 11 | card-169 retro, sv-SE orders these ASCII names like the invariant culture | none: a stated property of the test data; tr-TR carries the culture difference and the retro records it as a fact, not a defect |
| 12 | `docs/retros/card-171-2026-11-17.md`, empty `EndpointMethods`/`AvowMethods` throw `KeyNotFoundException` | new card 457 |
| 13 | card-171 retro, the CLI still selects the adapter itself (`new CSharpProvider()`) | covered by #347 (adds the C# adapter as a separate target; the CLI's adapter selection is its story) |
| 14 | card-171 retro, dead branch at `Program.cs:178-182` | new card 458 |
| 15 | card-171 retro, `CheckHash`'s unreachable null path reports a mismatch | none: already fixed on main (`CheckHash` returns false when the map's directory is null) |
| 16 | card-171 retro, the `.Handle` literal repeated in the adapter's emit sites | new card 459 |
| 17 | card-171 retro, 171-3 checks class and method separately, not nesting | new card 459 |
| 18 | card-171 retro, "The map change" (avow `csMethod` now names the generated method) | none: a description of shipped behaviour, not a limit |
| 19 | `docs/retros/card-172-2026-11-17.md`, review.md MINOR 5 (scans easy to fool) | new card 460 |
| 20 | card-172 retro, review.md MINOR 7 (missing-file warning hides an assembly-check message) | new card 458 |
| 21 | card-172 retro, review-2 finding 1 (`TimeoutException` has no output, names only `dotnet` or `git`) | new card 461 |
| 22 | card-172 retro, review-2 finding 2 (killed process still alive reads `ExitCode` and throws) | new card 461 |
| 23 | card-172 retro, review-2 stale comment at `StarvationProbe.cs:21` | new card 455 |
| 24 | card-172 retro, `TRACEABILITY.md:11` should say "before any generated file is read" | new card 455 |
| 25 | `.mob/records/201/follow-ups.md` / `review-3.md` finding 1 (end-of-file and lone-CR test gap) | new card 448 |
| 26 | follow-ups.md / review-3.md finding 2 (indented or longer closing fence) | new card 448 |
| 27 | follow-ups.md, merged-main gate: 15 Python failures that predate card 201 | new card 447 |
| 28 | follow-ups.md, merged-main gate: the gate does not rebuild `src/Avowry.Cli` | new card 446 |
| 29 | `review-3.md` finding 3 (refactor.md, slice.md lines out of date) | none: record reconciliation inside card 201's sign-off, no product work |
| 30 | `review-3.md` finding 4 (green-record.md section not marked discarded) | none: record line added at card 201's sign-off |
| 31 | `.mob/records/201/review-2.md` finding 2 (no positive ignored-output test) | new card 449 |
| 32 | review-2.md finding 3 (missing-git subtest trips the other rule, trims PATH) | new card 449 |
| 33 | review-2.md finding 4, git-error note (`path_is_tracked` treats a git failure as untracked) | new card 449 |
| 34 | review-2.md finding 4, two dead lines; `slice.md` named limit "two lines of dead code" | none: removed in 201f015 (review-3 section 3 confirms) |
| 35 | `.mob/records/201/slice.md`, `scripts/make-holdout-tasks.py` line 17 old-language prompt line | new card 450 |
| 36 | slice.md, "the holdout prose may name" the old language | new card 450 (a count report; rewriting the prose would change hashed bytes and is the owner's call) |
| 37 | review-2.md findings 1 and 5 (end anchor, pinned verdict hash) | none: fixed in card 201 by R201-2 (review-3 section 1) |
| 38 | slice.md, R201-1 items 1 to 8 | none: fixed in card 201 by R201-1 (review-2 "Each R201-1 fix") |

## New cards

| Card | Title | Depends on |
|---|---|---|
| 446 | The gate builds the CLI before the tests, so an older CLI build cannot fail every CLI test | none |
| 447 | The full Python suite passes on main and runs in CI, so a stale pin fails the day it goes stale | none |
| 448 | The holdout converter's end-of-file and lone-CR cases are pinned by tests, and an indented or longer closing fence closes the fence | 201 |
| 449 | The holdout converter's refusal rules are tested in both directions, and a git error on the input refuses | 201 |
| 450 | Holdout task prompts say Avowry, not the old language, before any baseline 2 run | 201 |
| 451 | An effect or type named like a generated failure-observer name is rejected with AV341, not left as a C# error | none |
| 452 | An endpoint whose failures have no declaration builds with zero warnings and takes no failure observer | none |
| 453 | The rule for which declaration line feeds a failure's step id lives once, in the compiler | 452 |
| 454 | A blocking failure observer cannot starve the thread pool, because event dispatch is bounded | none |
| 455 | TRACEABILITY says which failures are observed and when the map is read, and a test comment matches the runner | none |
| 456 | The map culture scan always has something to scan, ignores Math.Min and Math.Max, and covers every helper the writer calls | none |
| 457 | An adapter that leaves a method or file map empty gets a clear error, not an unhandled KeyNotFoundException | none |
| 458 | avowry trace reports a missing generated file and an assembly mismatch together, and has no unreachable branch | none |
| 459 | Test 171-3 checks the method inside its class, and the handler method name has one definition in the adapter | none |
| 460 | The nested dotnet helper scans catch the forms that fool them today, including a Kill method group | none |
| 461 | A timed-out test process reports its command and output, and a process that survives the kill still reports the timeout | none |

Card 445 is assumed taken; the numbering starts at 446 as instructed. Every draft passed `python scripts/check-story-persona.py <draft>` with no finding.

## Proposed rank

Each new card is placed right after an existing Ready card from `READY-BY-RANK.txt`. Where several new cards follow one Ready card they run in the order listed. Tooling that blocks the loop first, then defects and test gaps on shipped behaviour, then polish.

1. After card 177 (CI installs the packed tool on Windows and Linux): **446**, then **447**. Both are gate and CI hygiene: a stale CLI build or 15 red Python tests makes every merged-main gate noisy, so they come ahead of the publication path's later cards.
2. After card 144 (rerun Copilot's unavailable holdout rows): **450**, then **448**, then **449**. 450 blocks any valid baseline 2 run; 448 and 449 are the converter's defects and test gaps, kept next to the holdout work they protect.
3. After card 357 (a Fail call with a space before the parenthesis is checked like any other undeclared native Fail): **452**, then **457**, then **458**, then **451**. Defects in shipped generated code, the CLI and trace: 452 is a warning on valid source (breaks the zero-warning bar), 457 an unhandled exception, 458 a hidden diagnostic, 451 a clash reported as a C# error.
4. After card 373 (the reserved-name guard's tests do not pin all hits sorted by line, ...): **456**, then **460**, then **459**, then **453**. Test gaps and small tidy-ups on shipped behaviour; 453 follows 452 as it depends on it.
5. After card 444 (the lock properties are checked through every override, ...): **461**, then **454**, then **455**. 461 improves hung-test diagnostics, 454 is a real but best-effort-documented limit that changes generated output and moves pins, and 455 is documentation polish last.

## Vote
Yes adopts filing and placing the cards as described. A No names the one change it needs (a card to drop, merge or re-place).

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
