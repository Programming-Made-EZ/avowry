# A blocking failure observer cannot starve the thread pool, because event dispatch is bounded

- **Status:** Ready
- **Shape:** Story
- **Type:** bug
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`src/Avowry.Adapters.CSharp/CSharpProvider.cs` `AppendObserveFailureHelper`; `docs/TRACEABILITY.md`; `tests/Avowry.Acceptance.Tests`)
- **Source:** retro card 165, "Named limits and follow-ups" F7 (`.mob/records/165/review.md` F7, review-2 "bounded dispatch is a named follow-up"): one `Task.Run` per failure, so a blocking observer under a burst of 422s can starve the pool; the contract is documented and the dispatch is not bounded.
- **Depends on:** none
- **Story:** As Dana, I want a slow or blocking failure observer to be unable to slow the API that calls it, so that a logging hook I plug in during an incident cannot turn a burst of 422s into an outage.
- **Consumer value:** Tracing plugs in outside the runtime without a way to take the runtime down.
- **Acceptance criteria (at most 3, each failing on partial work; the red seat proves today's behaviour by running it):**
  1. **Scenario: [M][E] a blocked observer and a burst**
     - **Given** a generated API whose observer blocks until released, and 500 requests that each fail with a declared code
     - **When** the burst is sent and, during it, one request to a healthy endpoint
     - **Then** every failing request returns 422 and the healthy request answers within the test's normal time, and the number of pool threads the observer holds never exceeds the named bound; today the burst holds one pool work item per failure.
  2. **Scenario: [B] over the bound is dropped, not queued without limit**
     - **Given** the same blocked observer and more events than the bound
     - **When** the observer is released
     - **Then** it receives no more events than the bound allows plus the ones in flight, memory held for waiting events stays at the bound, and docs/TRACEABILITY.md says events are dropped under load.
  3. **Scenario: [O][I] a fast observer loses nothing**
     - **Given** an observer that returns at once and 10 failures one after another
     - **When** they are sent
     - **Then** the observer receives all 10 events with the same five fields (schema version, code, endpoint, step id, build id), and the 422 bodies are unchanged.
- **Not in this card:** the event's fields; which failures are observed (cards 452 and 455). The generated C# changes, so the orders pin and the Slice 176 golden move in this card and are re-recorded from a run under the heavy lock.
- **Done when:**

    dotnet test Avowry.sln --filter "Status!=Pending"
