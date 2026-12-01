# Card 166 map/trace GREEN (flag `link-in-the-map`)

Parent: b2c327f. Dual-path WriteMap and trace template line.

Command: `dotnet test tests/Avowry.Acceptance.Tests --filter FullyQualifiedName~LinkInTheMap166 --nologo --disable-build-servers`

LinkInTheMap166: 11 passed.

Off maps omit `template`. On maps write it last (avow/endpoint texts from the adapter maps; step/failure `""`). Trace prints `template <text>` when the field is non-empty; a missing field or JSON null is empty (R166-3 M4).
