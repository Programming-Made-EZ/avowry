#!/usr/bin/env python3
"""Refuse a seat process that started before its launch-row commit (AC-354, CC-014).

Usage: python scripts/check-seat-started-after-launch-commit.py --repo DIR --context CTX [--started-at ISO]
Exit 0 when HEAD has a launch row for CTX and either no process has started
or the process start is at or after the commit that first introduced that row.
Exit 1 with one stderr line otherwise.
The launch-row ts is write time, not process start.
"""
import argparse, json, re, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path


def parse_ts(value):
    if not value:
        return None
    text = value.strip().replace("Z", "+00:00")
    try:
        stamp = datetime.fromisoformat(text)
    except ValueError:
        return None
    if stamp.tzinfo is None:
        stamp = stamp.replace(tzinfo=timezone.utc)
    return stamp


def git(repo, *args):
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True, text=True, encoding="utf-8",
    )
    return result.returncode, result.stdout, result.stderr


def launch_row(repo, context):
    path = Path(repo) / ".mob/records/seat-use.jsonl"
    if not path.is_file():
        return None
    row = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        data = json.loads(line)
        if data.get("context") == context and data.get("event") is None:
            row = data
    return row


def blob_has_launch_row(blob, context):
    for row_line in blob.splitlines():
        if not row_line.strip():
            continue
        try:
            data = json.loads(row_line)
        except json.JSONDecodeError:
            continue
        if data.get("context") == context and data.get("event") is None:
            return True
    return False


def first_commit_with_row(repo, context):
    code, out, _ = git(
        repo, "log", "--reverse", "-G", re.escape(context), "--format=%H\t%cI",
        "--", ".mob/records/seat-use.jsonl",
    )
    if code != 0 or not out.strip():
        return None, None
    for line in out.splitlines():
        if "\t" not in line:
            continue
        sha, when = line.split("\t", 1)
        show_code, blob, _ = git(repo, "show", "%s:.mob/records/seat-use.jsonl" % sha)
        if show_code != 0:
            continue
        if blob_has_launch_row(blob, context):
            return sha, when.strip()
    return None, None


def check(repo, context, started_at=None):
    if launch_row(repo, context) is None:
        return 1, "no launch row for context %s" % context
    sha, when = first_commit_with_row(repo, context)
    if sha is None or parse_ts(when) is None:
        return 1, "no launch-row commit for context %s" % context
    if not started_at:
        return 0, "not started %s" % context
    start = parse_ts(started_at)
    commit_at = parse_ts(when)
    if start is None:
        return 1, "unusable started-at for context %s" % context
    if start < commit_at:
        return 1, "process %s started before launch-row commit %s" % (context, sha[:7])
    return 0, "ok %s" % context


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--context", required=True)
    ap.add_argument("--started-at", default="")
    a = ap.parse_args(argv)
    code, msg = check(Path(a.repo), a.context, started_at=a.started_at or None)
    stream = sys.stdout if code == 0 else sys.stderr
    stream.write(msg + "\n")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
