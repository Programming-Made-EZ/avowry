# Card 556 AC-342 / AC-343 GREEN

Watched 2026-11-30T23:36Z UTC on parent 882e5ec (RED, origin/main, push rc 0, 91 s).

```
python -m unittest tests.test_card_record_home_paths tests.test_cycle_line_guard -v
```

13 tests OK, 9.275 s on the green scripts. Related PreCommitRefusesAHomePath and TreeScanGatesByExitCode also OK (22 tests, 15.818 s).

Implemented:
- `home_paths.scrub_capture` (scrub_bytes then scrub_account_bytes) at the CLI capture boundary
- `scripts/check-card-record-home-paths.py` scans tracked and untracked `.mob/records` (gitignored files excluded); names path:line:form only
- `scripts/check-cycle-line.py` refuses a push whose HEAD sha is not on cycles.jsonl; `--require-verdict` covers state.json; `--save` writes the inspectable result
- `.githooks/pre-push` runs both guards before `mob_process.py check`
- Named untracked leaks scrubbed in the working tree (not committed): FIX-3/observer2.err, RED-1/commit.out, plus other hitting untracked records
- Real-repo scan: `ac-342-scan.txt` (`0 hits in 0 files`)
- Late cycle line 380 for 2fad351; RED line 381 for 882e5ec; root cause in `ac-343-root-cause.md`

Next: wake cycle lines 380 then 381 then this green line, one wake each, started by the facilitator.
