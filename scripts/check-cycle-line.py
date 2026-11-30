#!/usr/bin/env python3
"""Refuse a completed step or push whose HEAD sha is not on cycles.jsonl (AC-343).

Usage: python scripts/check-cycle-line.py [--repo DIR] [--cycles PATH]
       [--state PATH] [--sha SHA] [--require-verdict] [--save PATH]

Default cycles path: $MOB_COACH_DIR/cycles.jsonl, else
%USERPROFILE%/.mob-coach/avowry/cycles.jsonl (or $HOME/.mob-coach/avowry/cycles.jsonl).

Exit 0 and one stdout line when HEAD's sha appears on cycles.jsonl.
Exit 1 and one stderr line otherwise. --require-verdict also requires
state.json last_audited_line to cover that line. --save writes the
inspectable result (exit= and the message) so pre-push keeps it.
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path


class Failure(Exception):
    pass


def git(root, *args):
    try:
        done = subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
    except FileNotFoundError:
        raise Failure("git executable not found")
    return done.returncode, done.stdout, done.stderr


def default_cycles():
    env_dir = os.environ.get("MOB_COACH_DIR")
    if env_dir:
        return str(Path(env_dir) / "cycles.jsonl")
    home = os.environ.get("USERPROFILE") or os.environ.get("HOME") or str(Path.home())
    return str(Path(home) / ".mob-coach" / "avowry" / "cycles.jsonl")


def default_state(cycles_path):
    return str(Path(cycles_path).with_name("state.json"))


def resolve_head(repo, sha):
    if sha:
        return sha.strip()
    code, out, err = git(repo, "rev-parse", "HEAD")
    if code != 0:
        raise Failure("%s: not a git repository" % repo)
    return out.strip()


def sha_matches(listed, head):
    if not listed or not head:
        return False
    listed = listed.strip().lower()
    head = head.strip().lower()
    if len(listed) < 7 or len(head) < 7:
        return False
    return head.startswith(listed) or listed.startswith(head)


def load_cycles(path):
    target = Path(path)
    if not target.is_file():
        raise Failure("cycles.jsonl not found")
    rows = []
    text = target.read_text(encoding="utf-8")
    for number, line in enumerate(text.splitlines(), start=1):
        raw = line.strip()
        if not raw:
            continue
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            continue
        if not isinstance(data, dict):
            continue
        rows.append((number, data))
    return rows


def matching_line(rows, head):
    for number, data in rows:
        if sha_matches(str(data.get("sha") or ""), head):
            return number, data
    return None, None


def load_last_audited(state_path):
    target = Path(state_path)
    if not target.is_file():
        raise Failure("state.json not found")
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        raise Failure("state.json is unreadable")
    if not isinstance(data, dict):
        raise Failure("state.json is unreadable")
    value = data.get("last_audited_line")
    try:
        return int(value)
    except (TypeError, ValueError):
        raise Failure("state.json last_audited_line is missing")


def write_save(path, code, message):
    if not path:
        return
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("exit=%s\n%s\n" % (code, message.rstrip("\n")), encoding="utf-8", newline="\n")


def check(repo, cycles_path, state_path, sha, require_verdict):
    head = resolve_head(repo, sha)
    rows = load_cycles(cycles_path)
    number, _data = matching_line(rows, head)
    short = head[:7]
    if number is None:
        raise Failure("HEAD %s is not on cycles.jsonl" % short)
    message = "HEAD %s is on cycles.jsonl line %s" % (short, number)
    if require_verdict:
        last = load_last_audited(state_path)
        if last < number:
            raise Failure(
                "coach verdict does not cover cycles.jsonl line %s (HEAD %s, last_audited_line %s)"
                % (number, short, last)
            )
        message = "HEAD %s is on cycles.jsonl line %s; coach verdict covers line %s" % (
            short, number, last
        )
    return message


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", default=".")
    parser.add_argument("--cycles", default=None)
    parser.add_argument("--state", default=None)
    parser.add_argument("--sha", default=None)
    parser.add_argument("--require-verdict", action="store_true")
    parser.add_argument("--save", default=None)
    args = parser.parse_args(argv)
    cycles_path = args.cycles or default_cycles()
    state_path = args.state or default_state(cycles_path)
    try:
        message = check(args.repo, cycles_path, state_path, args.sha, args.require_verdict)
    except Failure as failure:
        write_save(args.save, 1, str(failure))
        sys.stderr.write("%s\n" % failure)
        return 1
    write_save(args.save, 0, message)
    sys.stdout.write("%s\n" % message)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
