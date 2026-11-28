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

# Retros dated on or after this day are checked when no path is given (ISO dates compare as text).
CUTOFF_DATE = "2026-11-27"

# The section: a level-2 heading, ended by the next level-1 or level-2 heading.
SECTION_TITLE = "Named limits and follow-ups"
SECTION_HEADING = re.compile(rf"^##\s+{re.escape(SECTION_TITLE)}\s*$", re.IGNORECASE)
SECTION_END = re.compile(r"^#{1,2}\s+")
BULLET = re.compile(r"^\s*[-*]\s+")

# What a follow-up bullet must carry: a card #id, or "none:" and a reason of 3 or more words.
CARD_ID = re.compile(r"#\d+")
REASONED_NONE = re.compile(r"\bnone:\s+(\S+\s+){2,}\S+", re.IGNORECASE)
ANY_NONE = re.compile(r"\bnone\b", re.IGNORECASE)

# Where a retro's date comes from: its "Date:" line first, else its file name.
DATE_LINE = re.compile(r"^Date:\s*(\d{4}-\d{2}-\d{2})", re.MULTILINE)
NAME_DATE = re.compile(r"(?:^|/)card-\d+-(\d{4}-\d{2}-\d{2})\.md$")

MISSING_SECTION = f"missing '## {SECTION_TITLE}' section"
EMPTY_SECTION = "section has no follow-up lines"
SHORT_NONE = "'none' requires a reason of at least 3 words"
NO_ID_OR_NONE = "follow-up line must carry a card #id or reasoned 'none: <reason of at least 3 words>'"


def retro_date(path, text):
    """The retro's own Date: line, else the date in its file name, else None."""
    found = DATE_LINE.search(text) or NAME_DATE.search(path.as_posix())
    return found.group(1) if found else None


def section_bullets(lines, heading):
    """Yield (line index, line) for each bullet between the heading and the next heading."""
    for index in range(heading + 1, len(lines)):
        line = lines[index]
        if SECTION_END.match(line):
            return
        if BULLET.match(line):
            yield index, line


def bullet_problem(line):
    """The reason a follow-up bullet fails, or None when it passes."""
    if CARD_ID.search(line) or REASONED_NONE.search(line):
        return None
    return SHORT_NONE if ANY_NONE.search(line) else NO_ID_OR_NONE


def check_retro(path):
    """Return the findings for one retro as (line number, reason) pairs."""
    lines = path.read_text(encoding="utf-8").splitlines()
    heading = next((i for i, line in enumerate(lines) if SECTION_HEADING.match(line)), None)
    if heading is None:
        return [(1, MISSING_SECTION)]
    bullets = list(section_bullets(lines, heading))
    if not bullets:
        return [(heading + 1, EMPTY_SECTION)]
    problems = ((index + 1, bullet_problem(line)) for index, line in bullets)
    return [(number, reason) for number, reason in problems if reason]


def default_retros(root):
    """The retros under <root>/docs/retros/ dated on or after the cutoff."""
    checked = []
    for path in sorted((Path(root) / "docs" / "retros").glob("*.md")):
        date = retro_date(path, path.read_text(encoding="utf-8"))
        if date is not None and date >= CUTOFF_DATE:
            checked.append(path)
    return checked


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("retros", nargs="*", help="retro files to check whatever their date")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args(argv)

    paths = [Path(name) for name in args.retros] if args.retros else default_retros(args.root)

    failed = False
    for path in paths:
        for number, reason in check_retro(path):
            print(f"{path}:{number}: {reason}", file=sys.stderr)
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
