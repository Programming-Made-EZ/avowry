#!/usr/bin/env python3
"""Mechanically convert holdout-format markers from Phrase to Avowry (card 199 rule)."""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

HEADING_PREFIX = b"### start.phrase"
LINE_END = rb"[ \t]*(?:\r\n|\n|\r|\Z)"
HEADING_PHRASE = re.compile(b"^" + re.escape(HEADING_PREFIX) + b"(?=" + LINE_END + b")")
FENCE_PHRASE_OPEN = re.compile(rb"^```([ \t]*)phrase(?=" + LINE_END + rb")")
DECL_AT_COL0 = re.compile(rb'^phrase([ \t]+")')
FENCE_CLOSE = re.compile(rb"^```[ \t]*(?:\r\n|\n|\r)?\Z")


def find_git_dir(path: Path) -> Path | None:
    current = path.resolve()
    if current.is_file():
        current = current.parent
    while True:
        if (current / ".git").exists():
            return current
        parent = current.parent
        if parent == current:
            return None
        current = parent


def git_toplevel(path: Path) -> Path | None:
    git = shutil.which("git")
    if git is None:
        return None
    result = subprocess.run(
        [git, "-C", str(path.parent), "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return None
    top = result.stdout.strip()
    return Path(top).resolve() if top else None


def path_is_tracked(path: Path, repo_root: Path, git: str) -> bool:
    try:
        relative = path.resolve().relative_to(repo_root)
    except ValueError:
        return False
    result = subprocess.run(
        [git, "-C", str(repo_root), "ls-files", "--error-unmatch", "--", str(relative).replace("\\", "/")],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode == 0


def path_is_gitignored(path: Path, repo_root: Path, git: str) -> bool:
    result = subprocess.run(
        [git, "-C", str(repo_root), "check-ignore", "--quiet", "--no-index", str(path)],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode == 0


def refuse_path(path: Path, *, is_output: bool) -> bool:
    """Return True when the path must be refused (fail closed)."""
    resolved = path.resolve()
    if find_git_dir(resolved) is None:
        return False

    git = shutil.which("git")
    if git is None:
        return True

    repo_root = git_toplevel(resolved)
    if repo_root is None:
        return True

    if path_is_tracked(resolved, repo_root, git):
        return True

    if is_output and not path_is_gitignored(resolved, repo_root, git):
        return True

    return False


def rewrite_heading(line: bytes, heading_count: list[int]) -> bytes:
    if HEADING_PHRASE.match(line) is None:
        return line
    suffix = line[len(HEADING_PREFIX) :]
    heading_count[0] += 1
    return b"### start.avowry" + suffix


def rewrite_fence_open(line: bytes, fence_count: list[int]) -> bytes:
    match = FENCE_PHRASE_OPEN.match(line)
    if match is None:
        return line
    fence_count[0] += 1
    return b"```" + match.group(1) + b"avowry" + line[match.end() :]


def rewrite_declaration(line: bytes, decl_count: list[int]) -> bytes:
    match = DECL_AT_COL0.match(line)
    if match is None:
        return line
    decl_count[0] += 1
    return b"avow to" + match.group(1) + line[match.end() :]


def convert_bytes(data: bytes) -> tuple[bytes, int, int, int]:
    decl_count = [0]
    heading_count = [0]
    fence_count = [0]
    in_phrase_fence = False
    lines = data.splitlines(keepends=True)
    out: list[bytes] = []
    for line in lines:
        if HEADING_PHRASE.match(line):
            out.append(rewrite_heading(line, heading_count))
            continue

        if in_phrase_fence and FENCE_CLOSE.match(line):
            in_phrase_fence = False
            out.append(line)
            continue

        if FENCE_PHRASE_OPEN.match(line):
            rewritten = rewrite_fence_open(line, fence_count)
            in_phrase_fence = True
            out.append(rewritten)
            continue

        if in_phrase_fence:
            out.append(rewrite_declaration(line, decl_count))
            continue

        out.append(line)

    return b"".join(out), decl_count[0], heading_count[0], fence_count[0]


def main(argv: list[str]) -> int:
    if len(argv) not in (1, 2):
        print("usage: convert-holdout-to-avow.py INPUT [OUTPUT]", file=sys.stderr)
        return 2

    source = Path(argv[0]).resolve()
    if not source.is_file():
        print("error: input is not a file", file=sys.stderr)
        return 2

    if refuse_path(source, is_output=False):
        return 1

    if len(argv) == 2:
        out_path = Path(argv[1]).resolve()
        if refuse_path(out_path, is_output=True):
            return 1

    payload = source.read_bytes()
    converted, n_decl, n_head, n_fence = convert_bytes(payload)

    if len(argv) == 2:
        out_path = Path(argv[1]).resolve()
        out_path.write_bytes(converted)
    else:
        source.write_bytes(converted)

    print(f"declarations={n_decl} headings={n_head} fences={n_fence}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))