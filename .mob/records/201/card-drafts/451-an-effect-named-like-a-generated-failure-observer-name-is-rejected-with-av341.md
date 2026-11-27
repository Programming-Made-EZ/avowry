# An effect or type named like a generated failure-observer name is rejected with AV341, not left as a C# error

- **Status:** Ready
- **Shape:** Story
- **Type:** bug
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`src/Avowry.Adapters.CSharp/ReservedNames.cs`; `tests/Avowry.Acceptance.Tests`)
- **Source:** retro card 165 (`docs/retros/card-165-2026-11-17.md`), "Named limits and follow-ups", third bullet: an effect named `AvowryFailureObserver` collides with the generated interface and gives a C# error instead of AV341. `ReservedNames.cs:20` holds `FailureObserverFile` but the reserved table at lines 34-37 does not list it.
- **Depends on:** none
- **Story:** As Dana, I want a clear AV341 when an avow program uses a name the generated failure observer needs, so that I never meet a C# compiler error in generated code for a name I chose in avow source.
- **Consumer value:** A name clash is reported against the avow line that holds it, in the product's own diagnostic, as every other reserved name is.
- **Acceptance criteria (at most 3, each failing on partial work; the red seat proves every "today" result by running it):**
  1. **Scenario: [O] the named collision**
     - **Given** a module with an effect named `AvowryFailureObserver`
     - **When** it is compiled
     - **Then** the compiler reports AV341 naming the effect and its line, and no C# is generated; today the build ends in a C# compile error.
  2. **Scenario: [M] every generated observer name**
     - **Given** each of `AvowryFailureObserver`, `IAvowryFailureObserver`, `AvowryFailureEvent`, `NoOpAvowryFailureObserver` and `FailureStepIds`, used once as a type name and once as an effect name
     - **When** each module is compiled
     - **Then** each gives AV341 (a theory row per name and use), and a source scan fails if a name the emitter writes from `ReservedNames` constants is missing from the reserved table.
  3. **Scenario: [B] a near name stays legal**
     - **Given** a module with an effect named `FailureObserver` (its lowercase constructor parameter differs from the generated `failureObserver`)
     - **When** it is compiled and built
     - **Then** it compiles with no AV341 and the generated C# builds with 0 warnings.
- **Not in this card:** changing any generated name or the orders hash pin.
- **Done when:**

    dotnet test Avowry.sln --filter "Status!=Pending"
