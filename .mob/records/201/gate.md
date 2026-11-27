# Card 201 gate (heavy run; written 2026-11-27T11:35:50Z from date -u)

Command: `dotnet test Avowry.sln --filter "Status!=Pending"` in ~/projects/wt-201 (card-201 at 3296d7f), run by the facilitator's gate201.sh: lock check of other mobs' heavy-*.lock files by PID, heavy-avowry.lock taken, the test run, the lock released.

## Try 1 (not a gate result)
The facilitator named the wrong solution file (Phrase.sln; this tree's is Avowry.sln), so dotnet exited in one second with rc=1 and no test ran. Its log:
```
lock check 2026-11-27T11:15:24Z:
seen: no other heavy-*.lock file
free
acquire 2026-11-27T11:15:24Z:
seen: no other heavy-*.lock file
acquired: pid=645093 winpid=40636
HEAD 3296d7fb3c352a9b485b7e5072b6ed7376f76b1d start 2026-11-27T11:15:24Z
rc=1 end 2026-11-27T11:15:25Z
release 2026-11-27T11:15:25Z:
released
```

## Try 2: the gate result
```
lock check 2026-11-27T11:15:42Z:
seen: no other heavy-*.lock file
free
acquire 2026-11-27T11:15:42Z:
seen: no other heavy-*.lock file
acquired: pid=645122 winpid=43864
HEAD 3296d7fb3c352a9b485b7e5072b6ed7376f76b1d start 2026-11-27T11:15:42Z
Passed!  - Failed:     0, Passed:   344, Skipped:     0, Total:   344, Duration: 2 s - Avowry.Compiler.Tests.dll (net8.0)
Passed!  - Failed:     0, Passed:  1583, Skipped:     0, Total:  1583, Duration: 19 m 23 s - Avowry.Acceptance.Tests.dll (net8.0)
rc=0 end 2026-11-27T11:35:28Z
release 2026-11-27T11:35:28Z:
released
```

Result: GREEN. Avowry.Compiler.Tests 344 of 344, Avowry.Acceptance.Tests 1583 of 1583, 0 failed, 0 skipped; rc=0. The lock was held 11:15:42Z to 11:35:28Z by WINPID 43864; no other mob's heavy lock was seen.
