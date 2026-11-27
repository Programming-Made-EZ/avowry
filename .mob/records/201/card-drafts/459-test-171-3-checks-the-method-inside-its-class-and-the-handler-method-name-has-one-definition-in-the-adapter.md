# Test 171-3 checks the method inside its class, and the handler method name has one definition in the adapter

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`tests/Avowry.Acceptance.Tests/CliReadsAdapterNames.cs` lines 201-202; `src/Avowry.Adapters.CSharp/CSharpProvider.cs`)
- **Source:** retro card 171, "Named limits and follow-ups": the ".Handle" literal is repeated in the adapter's emit sites, and 171-3 checks the class and the method separately, not nesting; `.mob/records/171/review.md` (MINOR 11 and the test-strength MINOR).
- **Depends on:** none
- **Story:** As Morgan, I want the map's `csMethod` test to prove the method is declared inside the class the map names, and the handler method name to be written once, so that a map that points at a method in the wrong class, or a renamed handler in one emit site, fails a test.
- **Consumer value:** A trace frame such as `CreateTaskHandler.Handle` always resolves to a real method of that class.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [E] class and method nest**
     - **Given** a planted generated file where the named method is declared in a different class than the named class (and a clean one)
     - **When** test 171-3 checks the map record
     - **Then** it fails on the planted file naming the class and method, and passes on the clean file and on tasks and orders.
  2. **Scenario: [O] one definition of the handler name**
     - **Given** `CSharpProvider.cs`
     - **When** a source scan reads it (a planted proof: a second `".Handle"` literal is flagged)
     - **Then** the handler method name is a single named constant used at every emit site, and no `".Handle"` literal remains outside it.
  3. **Scenario: [I] output unchanged**
     - **Given** tasks and orders
     - **When** the card is done
     - **Then** the generated C#, the map bytes and the orders pin are identical to before.
- **Done when:**

    dotnet test Avowry.sln --filter "Status!=Pending"
