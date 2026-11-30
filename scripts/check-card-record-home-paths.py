#!/usr/bin/env python3
"""Scan tracked and untracked card records for home paths (AC-342).

Usage: python scripts/check-card-record-home-paths.py [--repo DIR]

Reads local git only. Scans every tracked file and every untracked,
non-ignored file under .mob/records. Exit 1 on any hit, exit 0 on zero
hits. Output: path:line:form lines, then "N hits in M files". Never
prints matched text or the account name. Binary files (a NUL byte) are
skipped.
"""

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import home_paths  # noqa: E402

RECORDS_PREFIX = ".mob/records"


class Failure(Exception):
    pass


def git(root, *args):
    try:
        done = subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True,
            check=False,
        )
    except FileNotFoundError:
        raise Failure("git executable not found")
    stdout = done.stdout.decode("utf-8", "replace")
    stderr = done.stderr.decode("utf-8", "replace")
    return done.returncode, stdout, stderr


def record_paths(root):
    ordered = []
    seen = set()
    queries = (
        ["ls-files", "-z", "--", RECORDS_PREFIX],
        ["ls-files", "-z", "--others", "--exclude-standard", "--", RECORDS_PREFIX],
    )
    for args in queries:
        code, out, err = git(root, *args)
        if code != 0:
            raise Failure("cannot list card records: %s" % (err.strip() or out.strip() or "git ls-files failed"))
        for part in out.split("\0"):
            if not part:
                continue
            rel = part.replace("\\", "/")
            if rel in seen:
                continue
            seen.add(rel)
            ordered.append(rel)
    return ordered


def scan(root):
    accounts = home_paths.local_accounts()
    hits = []
    files = set()
    for rel in record_paths(root):
        target = Path(root) / rel
        if not target.is_file():
            continue
        data = target.read_bytes()
        if b"\0" in data:
            continue
        found = home_paths.find(rel, data.decode("utf-8", "replace"), accounts)
        if not found:
            continue
        files.add(rel)
        for hit in found:
            hits.append("%s:%s:%s" % (rel, hit.line, hit.form))
    return hits, files


def run(repo):
    code, out, err = git(repo, "rev-parse", "--show-toplevel")
    if code != 0:
        raise Failure("%s: not a git repository" % repo)
    root = out.strip()
    hits, files = scan(root)
    for line in hits:
        sys.stdout.write(line + "\n")
    sys.stdout.write("%s hits in %s files\n" % (len(hits), len(files)))
    return 1 if hits else 0


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", default=".")
    args = parser.parse_args(argv)
    try:
        return run(args.repo)
    except Failure as failure:
        sys.stderr.write("%s\n" % failure)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
