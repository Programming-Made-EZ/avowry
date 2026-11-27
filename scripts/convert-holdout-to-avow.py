#!/usr/bin/env python3
"""Mechanically convert holdout-format markers from Phrase to Avowry (card 199 rule)."""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

HEADING_OLD = re.compile(rb"^### start\.phrase[ \t]*(\r?\n)?$")
FENCE_OLD = re.compile(rb"^```[ \t]*phrase[ \t]*(\r?\n)?$")
DECL_OLD = re.compile(rb'^([ \t]*)phrase[ \t]+"')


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


def path_is_tracked(path: Path) -> bool:
    git = shutil.which("git")
    if git is None:
        return False
    top = git_toplevel(path)
    if top is None:
        return False
    try:
        relative = path.resolve().relative_to(top)
    except ValueError:
        return False
    result = subprocess.run(
        [git, "-C", str(top), "ls-files", "--error-unmatch", "--", str(relative).replace("\\", "/")],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode == 0


def convert_line(line: bytes, decl_count: list[int]) -> bytes:
    if HEADING_OLD.match(line):
        suffix = b""
        if line.endswith(b"\r\n"):
            suffix = b"\r\n"
        elif line.endswith(b"\n"):
            suffix = b"\n"
        return b"### start.avowry" + suffix

    if FENCE_OLD.match(line):
        suffix = b""
        if line.endswith(b"\r\n"):
            suffix = b"\r\n"
        elif line.endswith(b"\n"):
            suffix = b"\n"
        return b"```avowry" + suffix

    match = DECL_OLD.match(line)
    if match:
        decl_count[0] += 1
        return match.group(1) + b'avow to "' + line[match.end() :]

    return line


def convert_bytes(data: bytes) -> tuple[bytes, int]:
    decl_count = [0]
    if b"\n" in data:
        had_trailing_nl = data.endswith(b"\n") or data.endswith(b"\r\n")
        parts = data.splitlines(keepends=True)
        if parts and not (parts[-1].endswith(b"\n") or parts[-1].endswith(b"\r\n")):
            converted = [convert_line(part, decl_count) for part in parts[:-1]]
            converted.append(convert_line(parts[-1], decl_count))
            out = b"".join(converted)
        else:
            out = b"".join(convert_line(part, decl_count) for part in parts)
        if not parts:
            out = data
        return out, decl_count[0]
    converted = convert_line(data, decl_count)
    return converted, decl_count[0]


def main(argv: list[str]) -> int:
    if len(argv) not in (1, 2):
        print("usage: convert-holdout-to-avow.py INPUT [OUTPUT]", file=sys.stderr)
        return 2

    source = Path(argv[0]).resolve()
    if not source.is_file():
        print("error: input is not a file", file=sys.stderr)
        return 2

    if path_is_tracked(source):
        return 1

    if len(argv) == 2:
        out_path = Path(argv[1]).resolve()
        if path_is_tracked(out_path):
            return 1

    payload = source.read_bytes()
    converted, n = convert_bytes(payload)

    if len(argv) == 2:
        out_path = Path(argv[1]).resolve()
        out_path.write_bytes(converted)
    else:
        source.write_bytes(converted)

    print(n)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))