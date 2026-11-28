#!/usr/bin/env python3
"""Check that each retro's "Process improvement pick" names a numbered Decider with a counted tally.

Usage:
    python scripts/check-retro-pick.py [--root DIR] [retro.md ...]

A pick passes when it names the adopting Decider (D<digits>, found in
docs/decisions/INDEX.md) with an "<n> of <m>" tally (n at most m), or says
"none: <reason of at least 3 words>". With retro paths, each file is checked whatever
its date; with none, the retros under <root>/docs/retros/ dated 2026-11-27 or later
are checked. Findings print to stderr as "<file>:<line>: <reason>"; the exit code is 0
when every checked retro passes and 1 otherwise.
"""
import argparse
import importlib.util
import re
import sys
from pathlib import Path

# Reuse the follow-ups checker (its file name has a hyphen, so it is imported by path).
_spec = importlib.util.spec_from_file_location(
    "check_retro_followups", Path(__file__).resolve().parent / "check-retro-followups.py"
)
followups = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(followups)

SECTION_TITLE = "Process improvement pick"
SECTION_HEADING = re.compile(rf"^##\s+{re.escape(SECTION_TITLE)}\s*$", re.IGNORECASE)
SECTION_END = followups.SECTION_END
REASONED_NONE = followups.REASONED_NONE
ANY_NONE = followups.ANY_NONE

ADOPTED = re.compile(r"\badopted\s+as\s+(?:Decider\s+)?(D\d+)", re.IGNORECASE)
DECIDER_WORD = re.compile(r"\bDecider\s+(D\d+)", re.IGNORECASE)
ANY_D = re.compile(r"\b(D\d+)\b")
TALLY = re.compile(r"\b(\d+)\s+of\s+(\d+)\b")

MISSING_SECTION = f"missing '## {SECTION_TITLE}' section"
NO_DECIDER = "missing Decider D<digits> or reasoned 'none: <reason>'"
SHORT_NONE = "'none' requires a reason of at least 3 words"


def adopting_decider(text):
    """(D number, start of the text after it) for the adopting Decider, or None."""
    found = ADOPTED.search(text) or DECIDER_WORD.search(text) or ANY_D.search(text)
    return (found.group(1).upper(), found.end()) if found else None


def section_body(lines, heading):
    """The (line number, line) pairs after the heading line at index `heading`, up to the next section."""
    body = []
    for index in range(heading + 1, len(lines)):
        if SECTION_END.match(lines[index]):
            break
        body.append((index + 1, lines[index]))
    return body


def line_holding(body, position, default):
    """The line number of the body line holding character `position` of the joined text, else `default`."""
    offset = 0
    for number, line in body:
        if offset + len(line) >= position:
            return number
        offset += len(line) + 1
    return default


def decider_in_index(decider, root):
    """True when docs/decisions/INDEX.md under `root` lists the Decider; false when the file is absent."""
    index_path = Path(root) / "docs" / "decisions" / "INDEX.md"
    index_text = index_path.read_text(encoding="utf-8") if index_path.is_file() else ""
    return bool(re.search(rf"\[{re.escape(decider)}[\]/]", index_text))


def check_none_pick(body, heading_line):
    """Findings for a pick with no Decider: passes on a reasoned 'none', else says what is missing."""
    if any(REASONED_NONE.search(line) for _, line in body):
        return []
    for number, line in body:
        if ANY_NONE.search(line):
            return [(number, SHORT_NONE)]
    return [(heading_line, NO_DECIDER)]


def check_retro(path, root):
    """Return the findings for one retro as (line number, reason) pairs."""
    lines = path.read_text(encoding="utf-8").splitlines()
    heading = next((i for i, line in enumerate(lines) if SECTION_HEADING.match(line)), None)
    if heading is None:
        return [(1, MISSING_SECTION)]
    heading_line = heading + 1
    body = section_body(lines, heading)
    text = "\n".join(line for _, line in body)

    found = adopting_decider(text)
    if found is None:
        return check_none_pick(body, heading_line)

    decider, end = found
    pick_line = line_holding(body, end, heading_line)
    tally = TALLY.search(text, end)
    if tally is None:
        return [(pick_line, f"missing '<n> of <m>' tally for {decider}")]
    if int(tally.group(1)) > int(tally.group(2)):
        return [(pick_line, f"tally '{tally.group(0)}' must have n at most m")]
    if not decider_in_index(decider, root):
        return [(pick_line, f"Decider {decider} not found in docs/decisions/INDEX.md")]
    return []


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("retros", nargs="*", help="retro files to check whatever their date")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args(argv)

    paths = [Path(name) for name in args.retros] if args.retros else followups.default_retros(args.root)

    failed = False
    for path in paths:
        for number, reason in check_retro(path, args.root):
            print(f"{path}:{number}: {reason}", file=sys.stderr)
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
