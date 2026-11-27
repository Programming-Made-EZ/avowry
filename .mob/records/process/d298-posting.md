# D298 posting record (written 2026-11-27T23:21:11Z from date -u)

The adopted decisions D257 to D301 (43: D278 rescinded and D285 without a record were not posted) were posted to the Decisions category of GitHub Discussions (DIC_kwDOVSbx0s4DMIdR) with the facilitator's script, kept here as post_decisions.py, one post a minute, oldest first. Each body: the plain words (.mob/records/discussion-summaries.json), the full record from its area file, the vote table from its decider-result.json where one exists, and an invitation for objections. Commit ids appear only as code; no account path, owner name or commit link appears (checked on every dry-run body before posting). No rate-limit back-off was needed.

Run 1 (D257 to D297; its start time was not recorded) ended with D297 -> #507; run 2 (D298 to D301, posted after D298's record named the Decisions category) ended with D301 -> #511. A light query confirmed #469, #490 and #511 are in Decisions.

Links: .mob/records/discussions.tsv (43 rows appended) and the discussion field of docs/decisions/areas.json, shown in docs/decisions/INDEX.md's Discussion column (43 links).

Full Python suite on 8d057e8 (the D298 refactor): Ran 1060 tests, FAILED (failures=15, skipped=8); the 15 are the same older failures listed in .mob/records/201/gate.md (test_live_docs_266 and test_rename_196/197; card #447), and the four new tests pass.

## Checks of the posted bodies (coach WARN AC-050)

verify_bodies.py (kept here) checked all 43 bodies the posting used, as written to the facilitator's scratch folder by the dry run: the title format, no account path, no personal name (the names come from a file outside the repository), no commit link and no commit-like id outside code. Its output is verify-output.txt: 43 bodies, 0 problems. The committed copy of post_decisions.py reads the names it scrubs from that same outside file, so no personal name is in the repository (the first commit attempt was refused by the pre-commit personal-names check for exactly that).
