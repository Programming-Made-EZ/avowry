# Card 166 part 2 GREEN (D336 content plan)

Parent: 1ce6bd1 (PatternDocs166 RED). Docs match the adopted content plan.

Command:

```
dotnet test tests/Avowry.Acceptance.Tests --filter FullyQualifiedName~PatternDocs166 --nologo --disable-build-servers
```

Passed: 4. Failed: 0.

- GRAMMAR.md compilation-pipeline sentence names the source map and `avowry trace`.
- The old `[Avow("...")]` sentence is gone.
- AV341 drops `AvowAttribute`; `AvowryFailure`, `Avows`, `AvowSpecs` stay.
- CHEATSHEET.md says "`avowry trace` reads the source map." and no longer has "No `else`: plain call."

Cheat sheet: 2785 chars, 697 estimated tokens (cap 700). G4 remains in GRAMMAR.md (`tests/test_pattern_docs.py` 10 passed).

Hashes (sha256 of working files):

- docs/GRAMMAR.md 43d7be126bb9d11f55e51310c46e394f7f1fd53641097b9e52d841c2ab5d0c33
- docs/CHEATSHEET.md 3edd3c439e6abfef14e694620aace44116af06835a53a8c1c7138611c11ef255

Flag `link-in-the-map` stays default-off. Bar 6 seating is grok+copilot (D336). `scripts/run-llm-check.py` accepts `--model copilot`. LLM checks run against this working tree so Bar6 and R1 pin the recorded new hashes.

inbox_open.py: open entries: 72; unparsed lines: 0
