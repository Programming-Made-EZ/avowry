# A timed-out test process reports its command and its output, and a process that survives the kill still reports the timeout

- **Status:** Ready
- **Shape:** Story
- **Type:** bug
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`tests/Avowry.Acceptance.Tests/Support/ProcessRunner.cs`, `Support/NestedDotnet.cs` line 76, `Support/NestedDotnetSeam172.cs`; the callers' timeout branches)
- **Source:** card 172 record `.mob/records/172/review-2.md`, new findings 1 (the `TimeoutException` carries no process output and often names only `dotnet` or `git`, so callers' timeout diagnostics are dead code) and 2 (a killed process still alive after the 10-second bound makes `process.ExitCode` throw `InvalidOperationException`); retro card 172, "Named limits and follow-ups".
- **Depends on:** none
- **Story:** As Morgan, I want a test process that times out to say what it ran and what it printed, and to report the timeout even when the kill did not finish, so that a hung gate tells me which command hung and where, instead of one line and sometimes a different exception.
- **Consumer value:** A 20-minute hang in the gate is diagnosed from its first failure message.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [O][E] the message names the command and the output**
     - **Given** a child started with an argument list (`dotnet`, `test`, a project path) that prints to stdout and stderr and then outlives its limit
     - **When** the helper times out
     - **Then** the `TimeoutException` message holds the executable and the joined argument list, the limit, and the last 2,000 characters of stdout and of stderr; today it holds the file name and the limit.
  2. **Scenario: [B] a process that survives the kill**
     - **Given** the seam's fake process that is still alive after the 10-second exit bound
     - **When** the helper finishes
     - **Then** it reports the timeout (exit code -1, timed out) and throws no `InvalidOperationException`; the guard `HasExited ? ExitCode : -1` is proven by a mutant that reads `ExitCode` directly failing this subtest.
  3. **Scenario: [M] no dead timeout branch remains**
     - **Given** the callers that read `result.TimedOut` after the runner throws (for example the packed-tool and restored-package tests)
     - **When** a source scan reads the test tree (with a planted proof)
     - **Then** no test outside the runner's own tests reads `TimedOut` after a call that throws, and the diagnostics those branches printed are in the exception text.
- **Done when:**

    dotnet test Avowry.sln --filter "Status!=Pending"
