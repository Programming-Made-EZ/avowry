# An adapter that leaves a method or file map empty gets a clear error, not an unhandled KeyNotFoundException

- **Status:** Ready
- **Shape:** Story
- **Type:** bug
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`src/Avowry.Compiler/CompilationOutput.cs`, `src/Avowry.Compiler/ITargetAdapter.cs`, `src/Avowry.Cli/Program.cs` lines 96 and 128; `tests/Avowry.Compiler.Tests`)
- **Source:** retro card 171 (`docs/retros/card-171-2026-11-17.md`), first follow-up; `.mob/records/171/review.md` MINOR 3: an adapter that leaves `EndpointMethods` or `AvowMethods` at their empty defaults makes `WriteMap` throw `KeyNotFoundException` (only `CompilationFailedException` is caught); the same already holds for `EndpointFiles` and `AvowFiles`. Still present on main.
- **Depends on:** none
- **Story:** As Dana, I want a target adapter that forgets a map to be refused with a message naming what is missing, so that a second adapter's author (and I, running it) never meets a stack trace from the CLI.
- **Consumer value:** The adapter contract says what an adapter must return and the CLI checks it before it writes a map.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] a missing key is named**
     - **Given** a hand-built `CompilationOutput` for a module with one endpoint and one avow whose `EndpointMethods` lacks the endpoint
     - **When** the CLI's map step (through a testable function) runs
     - **Then** it reports "the adapter gave no method name for endpoint X", exits 2, writes no map and throws no exception; the same for an avow missing from `AvowMethods`, an endpoint missing from `EndpointFiles` and an avow missing from `AvowFiles`, each with its own message.
  2. **Scenario: [M] every key is reported at once**
     - **Given** an output missing two endpoints and one avow
     - **When** the check runs
     - **Then** the message lists all three, in a stable order.
  3. **Scenario: [I] the contract and the C# adapter**
     - **Given** `ITargetAdapter` and `CompilationOutput`
     - **When** a doc scan reads them and the C# adapter builds tasks and orders
     - **Then** both state that the four maps are required for every endpoint and avow, and the C# output builds with the map bytes unchanged.
- **Not in this card:** how the CLI selects its adapter (card 347).
- **Done when:**

    dotnet test Avowry.sln --filter "Status!=Pending"
