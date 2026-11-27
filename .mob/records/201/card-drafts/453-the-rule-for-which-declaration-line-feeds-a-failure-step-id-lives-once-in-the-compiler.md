# The rule for which declaration line feeds a failure's step id lives once, in the compiler

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`src/Avowry.Compiler/SourceMapIds.cs`, `src/Avowry.Cli/Program.cs`, `src/Avowry.Adapters.CSharp/CSharpProvider.cs`; `tests/Avowry.Acceptance.Tests`)
- **Source:** retro card 165, "Named limits and follow-ups" F5 (`.mob/records/165/review.md` F5): the choice of which declaration line feeds the step id is written twice (`FailureDeclaration` in the CLI and `FindFailureDeclaration` in the adapter); the hash rule is already single.
- **Depends on:** 452
- **Story:** As Morgan, I want one definition of which declaration a failure's step id comes from, next to `SourceMapIds.StepId`, so that the map written by the CLI and the ids compiled into the generated API can never name two different lines after a future edit.
- **Consumer value:** A production log line's step id always resolves, offline, to the line the map names.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [O] one definition**
     - **Given** the compiler, the CLI and the C# adapter
     - **When** a source scan reads them (with a planted proof: a copy of the rule put into a scanned file is flagged, a clean tree is not)
     - **Then** the rule is declared in the compiler only, and neither `Program.cs` nor `CSharpProvider.cs` holds its own copy.
  2. **Scenario: [M][E] ids agree where the first failing step is not the declaring step**
     - **Given** a module where the first step that can fail with a code is not the step that declares it (the composite shape of card 170's regression), plus an endpoint with several declared codes
     - **When** the map and the generated `FailureStepIds` are produced
     - **Then** for every failure the map's step id equals the generated constant and equals card 170's independent recompute.
  3. **Scenario: [I] bytes unchanged**
     - **Given** tasks and orders
     - **When** the card is done
     - **Then** the map bytes, the generated C# (the orders pin) and the Slice 176 golden are identical to before.
- **Done when:**

    dotnet test Avowry.sln --filter "Status!=Pending"
