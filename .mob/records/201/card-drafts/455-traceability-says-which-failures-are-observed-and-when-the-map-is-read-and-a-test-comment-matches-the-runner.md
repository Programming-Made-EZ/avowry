# TRACEABILITY says which failures are observed and when the map is read, and a test comment matches the runner

- **Status:** Ready
- **Shape:** Story
- **Type:** docs
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`docs/TRACEABILITY.md` lines 11 and 41; `tests/Avowry.Acceptance.Tests/StarvationProbe.cs` line 21; a guard test)
- **Source:** card 165 record `.mob/records/165/review-2.md` R2-3 (`TRACEABILITY.md`: "Only declared failure codes are observed" is loose); card 172 record `.mob/records/172/review-2.md` findings 3 (stale comment at `StarvationProbe.cs:21`) and 4 (`TRACEABILITY.md:11` should say "before any generated file is read"); retros card 165 and card 172.
- **Depends on:** none
- **Story:** As Ari, a cold-start coding agent reading the docs, I want TRACEABILITY.md to say exactly which failures raise an event and what trace reads first, so that I do not look for an event an endpoint-level failure never raises or expect a file to be read before the map.
- **Consumer value:** The page matches the behaviour a reader can observe.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [O] which failures are observed**
     - **Given** `docs/TRACEABILITY.md`
     - **When** a guard test reads the observer section
     - **Then** it says only failures that a `fails with` declaration reaches are observed (the same failures that have a map record) and that an endpoint-level `ensure ... else Code` still returns 422 with no event; the old sentence "Only declared failure codes are observed." is gone.
  2. **Scenario: [B] what trace reads first**
     - **Given** the trace section
     - **When** the guard reads it
     - **Then** it says the refusal happens "before any generated file is read" (the map itself is read first), and the old wording "before any file is read" is gone.
  3. **Scenario: [E] the comment matches the runner**
     - **Given** `StarvationProbe.cs` line 21 and `ProcessRunner`'s own summary
     - **When** the guard reads the comment
     - **Then** it no longer says the runner returns `TimedOut` true on expiry, and says what the runner does on expiry as its summary does.
- **Done when:**

    python -m unittest tests.test_traceability_wording_455
    dotnet test Avowry.sln --filter "Status!=Pending"
