"""Least-recently-used seat picker (proposal D321 part 2), run before every launch from ~/projects/phrase-lang.

python lru_pick.py [--seats N] [--write] [--exclude svc,svc]

Reads each service's newest probe row (.mob/records/probes/YYYY-MM-DD.jsonl) and every launch row in
.mob/records/seat-use.jsonl (rows without an "event" field). Eligible: the newest probe row is ok. --write keeps only
services the safety rules let write (codex is out until card 305 is Done). Order: never-launched first, then oldest last
launch; ties by fewest launches, then by name; claude last while the facilitator or coach runs on Claude (D327). With --seats N it assigns N seats so every eligible service is seated
once before any is seated twice. Prints one line per service and a PICK line."""
import argparse, glob, json

NO_WRITE = {"codex"}
ap = argparse.ArgumentParser()
ap.add_argument("--seats", type=int, default=1)
ap.add_argument("--write", action="store_true")
ap.add_argument("--exclude", default="")
a = ap.parse_args()
excluded = {s for s in a.exclude.split(",") if s}

probe = {}
for f in sorted(glob.glob(".mob/records/probes/2026-??-??.jsonl")):
    for line in open(f, encoding="utf-8"):
        if not line.strip():
            continue
        r = json.loads(line)
        d, t = r.get("driver"), r.get("taken_at")
        if d and t and (d not in probe or t > probe[d]["taken_at"]):
            probe[d] = r

last, count = {}, {}
for line in open(".mob/records/seat-use.jsonl", encoding="utf-8"):
    if not line.strip():
        continue
    r = json.loads(line)
    if r.get("event") is None and "ts" in r and r.get("seat"):
        s = r["seat"]
        count[s] = count.get(s, 0) + 1
        last[s] = max(last.get(s, ""), r["ts"])

rows = []
for s in sorted(set(probe) | set(last)):
    p = probe.get(s, {})
    ok = bool(p.get("ok"))
    why = []
    if not ok:
        why.append(f"probe {p.get('state', 'none')}")
    if a.write and s in NO_WRITE:
        why.append("no write seats until card 305")
    if s in excluded:
        why.append("excluded on the command line")
    rows.append((last.get(s, ""), count.get(s, 0), s, p.get("taken_at", "")[:19], not why, "; ".join(why)))

# D327: while the facilitator or the coach runs on Claude, claude ranks last among the eligible services
CLAUDE_LAST = True
eligible = sorted((r for r in rows if r[4]), key=lambda r: (CLAUDE_LAST and r[2] == 'claude', r[0], r[1], r[2]))
for r in sorted(rows, key=lambda r: (r[0], r[1], r[2])):
    print(f"{r[2]:8} last={r[0][:16] or 'never':16} launches={r[1]:4} probe={r[3] or '-':19} "
          + ("ELIGIBLE" if r[4] else "not eligible: " + r[5]))
pick = [eligible[i % len(eligible)][2] for i in range(a.seats)] if eligible else []
print("PICK " + (",".join(pick) if pick else "none eligible"))
