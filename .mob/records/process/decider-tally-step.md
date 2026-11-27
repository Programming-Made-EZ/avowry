# Decider tally step (answer to coach finding AC-017; 2026-11-27)

From now on a Decider record's tally is never retyped. The facilitator runs
`python <facilitator scratch>/decider_tally.py <ballots dir>` (the helper reads decider-result.json's result, counted_seats and tally counts, and names every role whose ballot was not counted) and pastes its line into the record. A role that is not counted because its CITE did not match is re-asked once (D171) before the record is written; if the re-ask is not counted either, the seat is replaced by the next seat in least-recently-used order.

The helper's text, for the record:

```python
"""Print a Decider record's tally line copied from decider-result.json (never retyped).

Usage: python decider_tally.py <ballots dir>
"""
import json
import sys
from pathlib import Path

d = json.loads((Path(sys.argv[1]) / "decider-result.json").read_text(encoding="utf-8"))
counted = d.get("counted_seats") or []
by_role = (d.get("tally") or {}).get("by_role") or {}
counts = (d.get("tally") or {}).get("counts") or {}
uncounted = [r for r in by_role if r not in counted]
parts = ", ".join(f"{n} {k}" for k, n in counts.items()) or "none"
line = f"Tally (copied from {Path(sys.argv[1]).as_posix()}/decider-result.json): result {d.get('result')}; counted seats {', '.join(counted) or 'none'}; counted votes {parts}"
if uncounted:
    line += f"; not counted: {', '.join(uncounted)} (unread: no exact CITE)"
print(line + ".")
```

It becomes a committed, tested repository script (scripts/, test first) as the first tooling step when the line restarts; until then the facilitator applies it by hand.
