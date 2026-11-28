#!/usr/bin/env python3
"""Check that each follow-up in a retro is a card #id or a reasoned "none: <reason>".

Usage:
    python scripts/check-retro-followups.py [--root DIR] [retro.md ...]

With retro paths, each file is checked whatever its date. With none, the retros
under <root>/docs/retros/ dated 2026-11-27 or later are checked; older retros are
history and are left as written. The date is the retro's own "Date:" line, else the
date in its file name. Findings print to stderr as "<file>:<line>: <reason>"; the
exit code is 0 when every checked retro passes and 1 otherwise.
"""
import argparse
import re
import sys
from pathlib import Path

FIRST_CHECKED_DATE = "2026-11-27"
SECTION_HEADING = re.compile(r"^##\s+Named limits and follow-ups\s*$", re.IGNORECASE)
END_HEADING = re.compile(r"^#{1,2}\s+")
BULLET = re.compile(r"^\s*[-*]\s+")
CARD_ID = re.compile(r"#\d+")
REASONED_NONE = re.compile(r"\bnone:\s+(\S+\s+){2,}\S+", re.IGNORECASE)
ANY_NONE = re.compile(r"\bnone\b", re.IGNORECASE)
DATE_LINE = re.compile(r"^Date:\s*(\d{4}-\d{2}-\d{2})", re.MULTILINE)
NAME_DATE = re.compile(r"(?:^|/)card-\d+-(\d{4}-\d{2}-\d{2})\.md$")


def retro_date(path, text):
    found = DATE_LINE.search(text)
    if found:
        return found.group(1)
    named = NAME_DATE.search(path.as_posix())
    return named.group(1) if named else None


def check_retro(path):
    """Return the findings for one retro as (line number, reason) pairs."""
    lines = path.read_text(encoding="utf-8").splitlines()
    heading = next((i for i, line in enumerate(lines) if SECTION_HEADING.match(line)), None)
    if heading is None:
        return [(1, "missing '## Named limits and follow-ups' section")]
    findings = []
    bullets = 0
    for index in range(heading + 1, len(lines)):
        line = lines[index]
        if END_HEADING.match(line):
            break
        if not BULLET.match(line):
            continue
        bullets += 1
        if CARD_ID.search(line) or REASONED_NONE.search(line):
            continue
        if ANY_NONE.search(line):
            findings.append((index + 1, "'none' requires a reason of at least 3 words"))
        else:
            findings.append(
                (index + 1, "follow-up line must carry a card #id or reasoned 'none: <reason of at least 3 words>'")
            )
    if bullets == 0:
        findings.append((heading + 1, "section has no follow-up lines"))
    return findings


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("retros", nargs="*", help="retro files to check whatever their date")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args(argv)

    if args.retros:
        paths = [Path(name) for name in args.retros]
    else:
        paths = []
        for path in sorted((Path(args.root) / "docs" / "retros").glob("*.md")):
            date = retro_date(path, path.read_text(encoding="utf-8"))
            if date is not None and date >= FIRST_CHECKED_DATE:
                paths.append(path)

    failed = False
    for path in paths:
        for number, reason in check_retro(path):
            print(f"{path}:{number}: {reason}", file=sys.stderr)
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
