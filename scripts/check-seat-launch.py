#!/usr/bin/env python3
"""Refuse a seat whose launch row is missing or whose probe is older than 60 minutes (AC-348, CC-013).

Usage: python scripts/check-seat-launch.py --seat-use FILE --context CTX [--now ISO]
Exit 0 when the context has a launch row and probe_taken_at is at most 60 minutes before ts.
Exit 1 with one stderr line otherwise.
"""
import argparse, json, sys
from datetime import datetime, timezone
from pathlib import Path

LIMIT_S = 60 * 60


def parse_ts(value):
    if not value:
        return None
    text = value.strip().replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(text)
    except ValueError:
        return None


def check(seat_use_path, context, now=None):
    path = Path(seat_use_path)
    if not path.is_file():
        return 1, "seat-use.jsonl not found"
    row = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        data = json.loads(line)
        if data.get("context") == context and data.get("event") is None:
            row = data
    if row is None:
        return 1, "no launch row for context %s" % context
    probe = parse_ts(row.get("probe_taken_at") or "")
    ts = parse_ts(row.get("ts") or now or "")
    if probe is None or ts is None:
        return 1, "launch row %s has no usable probe_taken_at" % context
    age = (ts - probe).total_seconds()
    if age > LIMIT_S:
        return 1, "probe older than 60 minutes for context %s" % context
    return 0, "ok %s" % context


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--seat-use", default=".mob/records/seat-use.jsonl")
    ap.add_argument("--context", required=True)
    ap.add_argument("--now", default="")
    a = ap.parse_args(argv)
    code, msg = check(a.seat_use, a.context, now=a.now or None)
    stream = sys.stdout if code == 0 else sys.stderr
    stream.write(msg + "\n")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
