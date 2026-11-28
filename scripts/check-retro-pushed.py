#!/usr/bin/env python3
"""Check that each retro's newest commit is reachable from origin/main, read from the local ref.

Usage:
    python scripts/check-retro-pushed.py [--root DIR] [retro.md ...]

With retro paths, each file is checked whatever its date; with none, the retros under
<root>/docs/retros/ dated 2026-11-27 or later are checked. Only local git is read
(refs/remotes/origin/main); no network is used. Output, one line per retro:
    <file>:<commit>: pushed to origin/main              (stdout)
    <file>:<commit>: not reachable from origin/main     (stderr)
    <file>:<commit or ->: cannot tell: <reason>         (stderr)
The exit code is 0 when every checked retro is pushed and 1 otherwise, including when
it cannot tell.
"""
import argparse
import importlib.util
import subprocess
import sys
from pathlib import Path

# Reuse the follow-ups checker (its file name has a hyphen, so it is imported by path).
_spec = importlib.util.spec_from_file_location(
    "check_retro_followups", Path(__file__).resolve().parent / "check-retro-followups.py"
)
followups = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(followups)

REMOTE_REF = "refs/remotes/origin/main"


class CannotTell(Exception):
    def __init__(self, reason, commit="-"):
        super().__init__(reason)
        self.reason = reason
        self.commit = commit


def git(root, *args):
    try:
        return subprocess.run(["git", "-C", str(root), *args], text=True, capture_output=True, check=False)
    except FileNotFoundError:
        raise CannotTell("git executable not found")


def check_retro(path, root):
    """Return the retro's newest commit when it is on origin/main, or raise CannotTell; None when not pushed."""
    try:
        relative = Path(path).resolve().relative_to(Path(root).resolve())
    except ValueError:
        raise CannotTell("path outside repository")
    logged = git(root, "log", "-n", "1", "--format=%H", "--", relative.as_posix())
    commit = logged.stdout.strip() if logged.returncode == 0 else ""
    if not commit:
        raise CannotTell("retro has no commit yet")
    remotes = git(root, "remote").stdout.split()
    if "origin" not in remotes:
        raise CannotTell("no origin remote", commit)
    if git(root, "rev-parse", "--verify", "--quiet", REMOTE_REF).returncode != 0:
        raise CannotTell("no " + REMOTE_REF, commit)
    ancestry = git(root, "merge-base", "--is-ancestor", commit, REMOTE_REF)
    if ancestry.returncode == 0:
        return commit, True
    if ancestry.returncode == 1:
        return commit, False
    raise CannotTell("cannot compare with " + REMOTE_REF, commit)


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("retros", nargs="*", help="retro files to check whatever their date")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args(argv)

    paths = [Path(name) for name in args.retros] if args.retros else followups.default_retros(args.root)

    failed = False
    for path in paths:
        try:
            commit, pushed = check_retro(path, args.root)
        except CannotTell as error:
            print(f"{path}:{error.commit}: cannot tell: {error.reason}", file=sys.stderr)
            failed = True
            continue
        if pushed:
            print(f"{path}:{commit}: pushed to origin/main")
        else:
            print(f"{path}:{commit}: not reachable from origin/main", file=sys.stderr)
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
