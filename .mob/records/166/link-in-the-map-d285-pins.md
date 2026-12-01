# Card 166 D285 Tasks/orders comment pins (born-green)

Parent: 1dda177. Bench-scorer GREEN e5b6c74 already on origin; copilot SIGN-OFF 1dda177.

These three tests pin remaining D285 part-3 verdicts on the Tasks demo and the orders fixture. They were born-green: CSharpProvider already strips `.avowry` / `native csharp` / `// When handled` / `// Given` when `link-in-the-map` is on (a61148e / b3ed07b). Held out of a fake red (same posture as the AvowAttribute reserved-name pin).

- Off Tasks golden and `reference/csharp/Orders.Specs/CreateOrderSpecs.cs` still carry the Off comment shape. Default goldens are not re-recorded as On.
- On compile of `demo/tasks/Tasks.avowry` has no source-file or step-copy comments.
- On compile of `tests/Avowry.Acceptance.Tests/Fixtures/orders.avowry` has the same.

Command: `dotnet test tests/Avowry.Acceptance.Tests --filter FullyQualifiedName~LinkInTheMap166 --nologo --disable-build-servers`

Heavy lock: taken 2026-12-01T16:08:22Z PID=51548 WINPID=51548 OWNER=avowry; released 2026-12-01T16:08:50Z.

LinkInTheMap166: 17 passed.

inbox_open.py: open entries: 70; unparsed lines: 0
