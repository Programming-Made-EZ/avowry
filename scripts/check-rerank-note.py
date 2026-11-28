#!/usr/bin/env python3
"""Check that a re-rank note was committed in or after the previous retro's commit (card 467).

Usage: python scripts/check-rerank-note.py [--repo DIR]

Reads local git history only (git -C <repo> ...); it never pushes, fetches or uses the network.
Order is git ancestry, never clock or file times. Exit 0 and one stdout line when a note
qualifies; exit 1 and one stderr line otherwise.
"""
import argparse
import os
import subprocess
import sys

RETRO_DIR = "docs/retros"
NOTE_DIR = ".mob/records/rerank"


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
    return done.returncode, done.stdout


def markdown_files(root, rel_dir):
    folder = os.path.join(root, *rel_dir.split("/"))
    if not os.path.isdir(folder):
        return []
    names = sorted(n for n in os.listdir(folder) if n.endswith(".md"))
    return ["%s/%s" % (rel_dir, n) for n in names if os.path.isfile(os.path.join(folder, n))]


def newest_commit(root, path):
    code, out = git(root, "log", "-n", "1", "--format=%H", "--", path)
    if code != 0:
        raise Failure("%s: cannot read commit log" % path)
    return out.strip()


def previous_retro(root):
    best = None
    for retro in markdown_files(root, RETRO_DIR):
        commit = newest_commit(root, retro)
        if not commit:
            continue
        if best is None:
            best = (retro, commit)
            continue
        if commit == best[1]:
            best = (min(best[0], retro), commit)
            continue
        code, _ = git(root, "merge-base", "--is-ancestor", best[1], commit)
        if code == 0:
            best = (retro, commit)
        elif code != 1:
            raise Failure("%s: cannot determine ancestry" % retro)
    return best


def is_uncommitted(root, note):
    code, out = git(root, "status", "--porcelain", "--", note)
    if code != 0:
        raise Failure("%s: cannot check status" % note)
    if out.startswith("??") or out.startswith("A "):
        return True
    return not newest_commit(root, note)


def run(repo):
    code, out = git(repo, "rev-parse", "--show-toplevel")
    if code == 128:
        raise Failure("%s: not a git repository" % repo)
    if code != 0:
        raise Failure("%s: cannot run git" % repo)
    root = out.strip()

    retro = previous_retro(root)
    if retro is None:
        raise Failure("%s: no retro found" % RETRO_DIR)
    retro_path, retro_commit = retro

    notes = markdown_files(root, NOTE_DIR)
    if not notes:
        raise Failure("%s: no re-rank note found under %s/" % (retro_path, NOTE_DIR))
    for note in notes:
        if is_uncommitted(root, note):
            raise Failure("%s: not committed" % note)

    for note in notes:
        note_commit = newest_commit(root, note)
        if note_commit == retro_commit:
            return "%s: committed in or after %s" % (note, retro_path)
        code, _ = git(root, "merge-base", "--is-ancestor", retro_commit, note_commit)
        if code == 0:
            return "%s: committed in or after %s" % (note, retro_path)
        if code != 1:
            raise Failure("%s: cannot determine ancestry against %s" % (note, retro_path))
    raise Failure("%s: older than the retro (%s)" % (notes[0], retro_path))


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", default=".")
    args = parser.parse_args(argv)
    try:
        line = run(args.repo)
    except Failure as failure:
        sys.stderr.write("%s\n" % failure)
        return 1
    sys.stdout.write("%s\n" % line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
