# An endpoint whose failures have no declaration builds with zero warnings and takes no failure observer

- **Status:** Ready
- **Shape:** Story
- **Type:** bug
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`src/Avowry.Adapters.CSharp/CSharpProvider.cs`; `tests/Avowry.Acceptance.Tests/FailureObserverGenerated165.cs`)
- **Source:** card 165 record `.mob/records/165/review-2.md`, R2-1 (an endpoint whose only failures have no `fails with` declaration emits an empty `switch (failure.Code) { }`, warning CS1522; fix: one predicate "has at least one failure with a declaration" at the four sites) and R2-2 (the per-code theory takes `endpoint.Failures` as "declared"); retro card 165, "Named limits and follow-ups". Still present on main (`AppendFailureObserverCall`).
- **Depends on:** none
- **Story:** As Dana, I want generated C# for any valid avow program to build with zero warnings, including an endpoint that fails only through an endpoint-level `ensure ... else Code`, so that the zero-warning bar I rely on holds for every source shape.
- **Consumer value:** A program that is valid today does not start to warn after a tracing feature I did not ask for.
- **Acceptance criteria (at most 3, each failing on partial work; the red seat proves each "today" result by building):**
  1. **Scenario: [Z][O] no declaration, no observer plumbing**
     - **Given** a module whose endpoint has one failure, from an endpoint-level `ensure ... else Code`, and no `fails with` declaration
     - **When** its generated C# is built
     - **Then** the build has 0 warnings (no CS1522), and the endpoint has no observer constructor parameter, no `ObserveFailure` helper, no `switch` and no extra argument in the spec factory call; today it warns CS1522.
  2. **Scenario: [M][B] a mixed endpoint**
     - **Given** an endpoint with one declared code and one undeclared code
     - **When** it is generated
     - **Then** the switch has exactly one case, for the declared code, and the failure theory takes its "declared" set from the `fails with` declarations and passes on this module as well as on tasks and orders.
  3. **Scenario: [I] declared programs are byte-identical**
     - **Given** the tasks and orders modules, which declare every code
     - **When** the card is done
     - **Then** their generated C# is byte-identical to before (the orders pin and the Slice 176 golden do not move).
- **Not in this card:** where the declaration-line rule lives (card 453); bounded dispatch (card 454).
- **Done when:**

    dotnet test Avowry.sln --filter "Status!=Pending"
