#!/usr/bin/env python3
"""Refuse first work unless the card's task-force.md is already an ancestor commit (AC-339).

Usage: python scripts/check-task-force-ancestor.py --repo DIR --card N [--index]

Reads local git only. Exit 0 and one stdout line when the order holds (or a recorded
history exception applies). Exit 1 and one stderr line otherwise. The index check
never consults the exception file: new same-commit slips are always refused.
"""
import argparse
import json
import os
import subprocess
import sys

EXCEPTIONS_PATH = ".mob/records/process/task-force-ancestor-exceptions.json"
WORK_PREFIXES = ("tests/", "scripts/", "src/", "tools/")
GIT_EXIT_NOT_A_REPOSITORY = 128
GIT_EXIT_NOT_ANCESTOR = 1


class Failure(Exception):
    pass


def git(root, *args):
    try:
        done = subprocess.run(
            ["git", "-C", root, *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
    except FileNotFoundError:
        raise Failure("git executable not found")
    return done.returncode, done.stdout, done.stderr


def roster_path(card):
    return ".mob/records/%s/task-force.md" % card


def is_work_path(path):
    posix = path.replace("\\", "/")
    return any(posix == prefix[:-1] or posix.startswith(prefix) for prefix in WORK_PREFIXES)


def head_has_roster(root, path):
    code, _, _ = git(root, "cat-file", "-e", "HEAD:%s" % path)
    return code == 0


def staged_paths(root):
    code, out, err = git(root, "diff", "--cached", "--name-only", "-z")
    if code != 0:
        raise Failure("cannot read the index: %s" % (err.strip() or out.strip() or "git diff failed"))
    return [p for p in out.split("\0") if p]


def first_add_commit(root, path):
    code, out, err = git(root, "log", "--diff-filter=A", "--follow", "--reverse", "--format=%H", "--", path)
    if code != 0:
        raise Failure("%s: cannot read commit log" % path)
    lines = [line for line in out.splitlines() if line.strip()]
    return lines[0] if lines else None


def first_work_commit(root, card):
    paths = ["tests", "scripts", "src", "tools"]
    existing = [p for p in paths if os.path.isdir(os.path.join(root, p)) or os.path.isfile(os.path.join(root, p))]
    if not existing:
        return None
    code, out, err = git(
        root, "log", "--reverse", "-F", "--grep", "Card %s" % card, "--format=%H", "--", *existing
    )
    if code != 0:
        raise Failure("cannot read work commit log")
    lines = [line for line in out.splitlines() if line.strip()]
    return lines[0] if lines else None


def load_exceptions(root):
    path = os.path.join(root, *EXCEPTIONS_PATH.split("/"))
    if not os.path.isfile(path):
        return []
    try:
        data = json.loads(open(path, encoding="utf-8").read())
    except (OSError, json.JSONDecodeError):
        return []
    items = data.get("exceptions") if isinstance(data, dict) else None
    return items if isinstance(items, list) else []


def matching_exception(root, card, work_sha):
    for item in load_exceptions(root):
        if not isinstance(item, dict):
            continue
        if item.get("card") != card and str(item.get("card")) != str(card):
            continue
        listed = str(item.get("first_work") or "")
        if listed and work_sha.startswith(listed):
            return listed
    return None


def check_index(root, card):
    path = roster_path(card)
    staged = staged_paths(root)
    work_staged = any(is_work_path(p) for p in staged)
    roster_staged = path in staged or path.replace("/", os.sep) in staged
    roster_in_head = head_has_roster(root, path)
    if work_staged and roster_staged and not roster_in_head:
        raise Failure("Card %s: task-force.md is staged in the same index as first work" % card)
    if work_staged and not roster_in_head:
        raise Failure("Card %s: first work is staged but task-force.md is not in HEAD" % card)
    if work_staged and roster_in_head:
        return "Card %s: task-force.md is in HEAD before staged work" % card
    if roster_staged:
        return "Card %s: task-force.md staged; no work staged" % card
    if roster_in_head:
        return "Card %s: task-force.md is in HEAD before staged work" % card
    raise Failure("Card %s: no task-force.md" % card)


def check_history(root, card):
    path = roster_path(card)
    roster_sha = first_add_commit(root, path)
    work_sha = first_work_commit(root, card)
    if roster_sha is None and work_sha is None:
        raise Failure("Card %s: no task-force.md" % card)
    if roster_sha is None:
        listed = matching_exception(root, card, work_sha)
        if listed:
            return "Card %s: recorded exception for %s (task-force.md was not an ancestor of first work)" % (
                card, listed
            )
        raise Failure("Card %s: first work is staged but task-force.md is not in HEAD" % card)
    if work_sha is None:
        return "Card %s: task-force.md committed; no work commit yet" % card
    if roster_sha == work_sha:
        listed = matching_exception(root, card, work_sha)
        if listed:
            return "Card %s: recorded exception for %s (task-force.md was not an ancestor of first work)" % (
                card, listed
            )
        raise Failure(
            "Card %s: task-force.md was committed in the same commit as first work (%s)" % (card, work_sha[:7])
        )
    code, _, _ = git(root, "merge-base", "--is-ancestor", roster_sha, work_sha)
    if code == 0:
        return "Card %s: task-force.md committed before first work" % card
    listed = matching_exception(root, card, work_sha)
    if listed:
        return "Card %s: recorded exception for %s (task-force.md was not an ancestor of first work)" % (
            card, listed
        )
    raise Failure(
        "Card %s: task-force.md was committed in the same commit as first work (%s)" % (card, work_sha[:7])
    )


def run(repo, card, index):
    code, out, err = git(repo, "rev-parse", "--show-toplevel")
    if code == GIT_EXIT_NOT_A_REPOSITORY:
        raise Failure("%s: not a git repository" % repo)
    if code != 0:
        raise Failure("%s: cannot run git" % repo)
    root = out.strip()
    if index:
        return check_index(root, card)
    return check_history(root, card)


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", default=".")
    parser.add_argument("--card", required=True)
    parser.add_argument("--index", action="store_true")
    args = parser.parse_args(argv)
    try:
        line = run(args.repo, args.card, args.index)
    except Failure as failure:
        sys.stderr.write("%s\n" % failure)
        return 1
    sys.stdout.write("%s\n" % line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
