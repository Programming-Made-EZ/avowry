# Non-author review of card 166 part 2 GREEN (D336)

You are a read-only reviewer. Do not edit files, do not commit, do not push, do not start other seats. TRY TO BREAK the change. Reply with exactly one of:

- `SIGN-OFF` and any MINOR findings
- `CHANGES` and the blocking findings that must be fixed before more 166 product lands

RED: 1ce6bd1 (`Card 166 RED: GRAMMAR.md and cheat sheet still name AvowAttribute`).
GREEN: 37888ac (`Card 166 GREEN: source map and avowry trace in GRAMMAR and cheat sheet`).
Author: grok facilitator ctx-fac-grok-20261201-0855. You are a different family (copilot).

## What GREEN claims

- Flag `link-in-the-map` stays default-off.
- `docs/GRAMMAR.md` compilation-pipeline sentence is: "Each generated target symbol is linked from the source map, not from an attribute on the generated type. `avowry trace` prints the map record, including the template text the symbol came from."
- AV341 drops the reserved type name `AvowAttribute`. `AvowryFailure`, `Avows`, `AvowSpecs` stay.
- `docs/CHEATSHEET.md` says "`avowry trace` reads the source map." and no longer has "No `else`: plain call." Estimated tokens 697 (cap 700). G4 stays in GRAMMAR.md.
- `refreeze-166` machine lines sit next to D238's `refreeze-162`. R1 reads the newest freeze marker.
- Bar 6 seating is `llm-check-grok.json` and `llm-check-copilot.json`. `llm-check-codex.json` is historical until Codex resets Dec 5 11:55 AM. No bar is suspended.
- Grok and copilot each passed 13 of 13 specs, proof_level specs-passed, hashes equal the recorded new GRAMMAR/CHEATSHEET hashes. Attempt 1 of each failed (build / compile) and is recorded; attempt 2 passed.

Evidence: `.mob/records/166/pattern-docs-red.md`, `.mob/records/166/pattern-docs-green.md`, `.mob/records/166/run-grok.md`, `.mob/records/166/run-copilot.md`, `.mob/records/166/refreeze-proposal-d336.md`, `.mob/records/166/d336-result.md`. Tests: `PatternDocs166` 4 passed; `UsableV1.Bar6_*` and `UsableV1Closure.R1` passed.

Not in this GREEN: removing the flag at Done; merging `~/projects/wt-166` branch `card-166`; SourceMapWriter extract (R166-1); Codex rerun.

## Files to read

- `git show 1ce6bd1` and `git show 37888ac`
- `docs/GRAMMAR.md` (pipeline paragraph and AV341 row)
- `docs/CHEATSHEET.md` (first paragraph)
- `docs/decisions/language-and-grammar.md` (`refreeze-166`)
- `tests/Avowry.Acceptance.Tests/PatternDocs166.cs`
- `tests/Avowry.Acceptance.Tests/UsableV1.cs` (Bar6Failure models)
- `tests/Avowry.Acceptance.Tests/UsableV1Closure.cs` (newest freeze marker)
- `docs/usable-v1/llm-check-grok.json` and `docs/usable-v1/llm-check-copilot.json`
- `scripts/run-llm-check.py` (`--model copilot`)

## Break it

- The two bound pages must not still describe `[Avow]` / `AvowAttribute` as the way to recover a generated symbol.
- AV341 must not reserve `AvowAttribute`.
- Cheat sheet estimated tokens must stay at most 700 (`ceil(chars/4)`).
- R1 must pin the working GRAMMAR and CHEATSHEET hashes as the newest freeze's new hashes.
- Bar 6 must require grok and copilot current hashes, and ignore `llm-check-codex.json`.
- The flag must stay default-off.
- Off generated C# may still emit `[Avow]` until the flag is removed at Done; that is not a part-2 defect.
