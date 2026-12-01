# Proposal for Decider D336: card 166 part 2 re-freeze (D72, D127, D238) of the documents the LLM-customer check reads

Facilitator, 2026-12-01 UTC, main at 14f636e (card 166 parts 1 and 3 on origin behind default-off flag `link-in-the-map`). VOTE on this record: adopt the re-freeze below so that GRAMMAR.md and the cheat sheet stop describing `[Avow]` / `AvowAttribute` and describe the source map and `avowry trace` instead, and so that the LLM-customer check runs against those bytes.

STANDING-RULES PREFLIGHT: D72 and D127 (a re-freeze in one Decider, with old and new hashes and a token report), D238 (the card 162 freeze; its new hashes are this proposal's old hashes for the seven bound content files), D111 (traceability is a source map and a trace command), D285 (card 166 sequencing: part 2 is this re-freeze; no bar is suspended), D136 (default-off flags; `link-in-the-map` stays off until 166 is Done), TDD red-first (the red lands before any edit to the two pages), D301 (expected outcome named below). Dispatch 08:55 PT 2026-12-01: Codex quota-reached until Dec 5 11:55 AM; grok, copilot and cursor may run `scripts/run-llm-check.py`; changing the bound pages still needs this re-freeze Decider. This proposal changes no agreement text.

THE FACTS (recomputed by command on main at 14f636e, raw bytes):

| File | Old sha256 (D238 new / current working file) | This vote |
|---|---|---|
| docs/GRAMMAR.md | 92029d22b0aaf52d266ef2710238a75cb5908afeacf1146e44343a808dc9d222 | will change (content plan below) |
| docs/CHEATSHEET.md | 3611d24bac1de57a2b0de0225a6125916c9a610a899697cb37660b65107cc189 | will change (content plan below) |
| bench/usable-v1-llm-check/tasks/U1-add-endpoint/prompt.md | 61c0e7b02ad5caffa1a319dceb268c56b5f6528974dfb1b533ae9869daed4019 | unchanged |
| .../U1-add-endpoint/outcomes.json | 57d330cc5fad87974aa23dab133fa86bfe0b5422644a36b7c37e09aabe5380d1 | unchanged |
| bench/usable-v1-llm-check/suite.json | 5ad91957db8fc1703287d4bd98f3fad91af35e4122e718cc1b9ec82eb3fe7962 | unchanged |
| demo/tasks/Tasks.avowry | eee88242de7ffba4b5860420231b32545c7f229c61cd8600bcab3cf81f200306 | unchanged |
| tests/Avowry.Acceptance.Tests/Fixtures/orders.avowry | 4d7a24b9877a79b43b308d5052cb3a807af0dd88465399b9fc639958a4f637f8 | unchanged |
| tools/Avowry.Bench/Program.cs (informational) | ac840d7fde45991fd7f1ec37ad8504aafe8d6ab07c1eb2833c862acc45ce8102 (moved since D238 by card 166 part 1) | unchanged by this freeze |
| scripts/run-llm-check.py (informational) | 88e17459c8c2d226821948745baf43d722c2510cb48ff390461d0b4c0d31e465 | unchanged |

Token report today: GRAMMAR 5469 (21874 chars); cheat sheet 693 (2771 chars; cap 700); documentation block about 6163. Room on the sheet: 29 characters before the 700 cap.

CONTENT PLAN (the green matches this; a green that does not match is a new proposal):

1. docs/GRAMMAR.md compilation-pipeline sentence (today: "Each generated target symbol carries its source avow (C#: `[Avow("...")]` attribute), so an LLM reading generated code can always trace back to the avow.") becomes: "Each generated target symbol is linked from the source map, not from an attribute on the generated type. `avowry trace` prints the map record, including the template text the symbol came from."
2. The AV341 table row drops the reserved type name `AvowAttribute` (R166-3 M6). The other reserved names in that row stay.
3. docs/CHEATSHEET.md gains the sentence "`avowry trace` reads the source map." and drops the four words "No `else`: plain call." so estimated tokens stay at most 700. The ensure-without-else rule stays in GRAMMAR.md (already tested as G4).
4. FLAGS.md is not a bound file. The flag `link-in-the-map` stays default-off. The two bound pages describe the map and `avowry trace` (card 166 criterion 2). Off generated C# may still emit `[Avow]` until the flag is removed at Done.

BAR 6 WHILE CODEX IS OUT: D285 asked for grok and Codex checks and said no bar is suspended. Codex is quota-reached until Dec 5 11:55 AM. Dispatch names grok, copilot and cursor as the seats that may run the check. This vote adopts: bar 6 stays unsuspended; the two evidence files that count after this freeze are `docs/usable-v1/llm-check-grok.json` and `docs/usable-v1/llm-check-copilot.json` (two families with quota); the Bar6 test is updated in the green that records the new hashes so it requires those two names; `llm-check-codex.json` stays as historical evidence until Codex reruns at its reset, and does not gate until then.

R1 AND HASHES: the working files are still the D238 bytes. This vote authorizes editing GRAMMAR.md and CHEATSHEET.md as in the content plan. After the green, the facilitator records old = today's hashes, new = post-green hashes as `refreeze-166` machine lines next to D238's `refreeze-162` lines, and R1 reads the newest freeze marker. A second vote is not required if the green matches this content plan. Token report of the new sheet is recorded on that same line.

THE FREEZE WINDOW (from the green that records the hashes until both LLM checks land): nothing else edits the seven bound content files. Grok's check and copilot's check follow that green. Card 166 stays In Progress until both pass.

EXPECTED OUTCOME (D301): a cold model still adds the U1 endpoint from the two pages, and a reader of those pages traces a generated symbol through the source map and `avowry trace`. Observed afterwards by the two LLM-check JSON files (passed, specs-passed, hashes equal to the recorded new) and by the pattern-doc needles.

DECISION ASKED: adopt this re-freeze of D72 and D127 for card 166 part 2, including the Bar 6 seating while Codex is out.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
