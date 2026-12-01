#!/usr/bin/env python3
"""Refuse a commit that changes both tests/ and production paths (AC-352, CC-013).

Usage: python scripts/check-red-before-green.py [--repo DIR] [--sha SHA]
Exit 0 when the commit does not mix tests and production.
Exit 1 with one stderr line otherwise.
"""
import argparse, subprocess, sys
from pathlib import Path


def git_names(repo, sha):
    result = subprocess.run(
        ["git", "-C", str(repo), "diff-tree", "--no-commit-id", "--name-only", "-r", sha],
        capture_output=True, text=True, encoding="utf-8", check=True,
    )
    return [line.replace("\\", "/") for line in result.stdout.splitlines() if line.strip()]


def is_test(path):
    return path.startswith("tests/")


def is_production(path):
    if is_test(path):
        return False
    if path.startswith(".mob/") or path.startswith("board/") or path.startswith("docs/"):
        return False
    if path in {"HANDOFF.md", "MOB.md", "DRIVERS.md", "TEAM_WORKING_AGREEMENT.md"}:
        return False
    return path.startswith("scripts/") or path.startswith(".githooks/") or path.endswith(".py")


def check(repo, sha):
    names = git_names(repo, sha)
    tests = [name for name in names if is_test(name)]
    production = [name for name in names if is_production(name)]
    if tests and production:
        return 1, "commit %s changes tests and production" % sha[:7]
    return 0, "ok %s" % sha[:7]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--sha", default="HEAD")
    a = ap.parse_args(argv)
    repo = Path(a.repo)
    code, msg = check(repo, a.sha)
    stream = sys.stdout if code == 0 else sys.stderr
    stream.write(msg + "\n")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
