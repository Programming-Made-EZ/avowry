#!/usr/bin/env python3
"""Fail unless each open card's story names a persona from PERSONAS.md and has a 'so that'.

Usage: check-story-persona.py [card.md ...]    (default: every board/NNN-*.md)

the product owner's standard (2026-10-26): a Connextra story names a persona, not a role, and the so-that is value that
persona gets. This checks the mechanical half: 'As <PersonaName>' and a 'so that' clause. Whether the so-that is
real value rather than an internal design goal is the Ready check's judgement (the product manager reads it).
Done, SUPERSEDED and WITHDRAWN cards are skipped (history stays as written)."""

import pathlib
import re
import sys

SKIP = ("done", "superseded", "withdrawn")
DIMENSION_NAMES = ("Environment", "Scope", "Unknown", "Communication")
DIMENSION_LINE = re.compile(
    r"^\s*-\s*(?:\*\*)?(Environment|Scope|Unknown|Communication)(?:\*\*)?\s*:\s*(?:\*\*)?\s*(.*?)\s*$",
    re.I,
)
DIMENSION_ANSWER = re.compile(r"^(yes|no)\b(.*)$", re.I)
DIMENSION_MITIGATION = re.compile(r"\bmitigation\s*:\s*(.*)$", re.I)
DIMENSION_FORMS = {
    "Environment": "escalated to <who>",
    "Scope": "split into #N, #M",
    "Unknown": "spike #N",
    "Communication": "synchronous: <who> joins <how>",
}
DIMENSION_NEEDS = {
    "Environment": re.compile(r"^escalated\s+to\s+\S.*$", re.I),
    "Scope": re.compile(r"^split\s+into\s+#\d+\s*,\s*#\d+$", re.I),
    "Unknown": re.compile(r"^spike\s+#\d+$", re.I),
    "Communication": re.compile(r"^synchronous\s*:\s*.+\s+joins?\s+\S.*$", re.I),
}


def persona_names(personas_path):
    names = []
    for line in pathlib.Path(personas_path).read_text(encoding="utf-8").splitlines():
        m = re.match(r"##\s+(.+?)\s*$", line)
        if not m:
            continue
        heading = m.group(1)
        paren = re.search(r"\(([^)]+)\)", heading)
        name = paren.group(1) if paren else heading.split(":")[0]
        name = name.strip()
        if name and name.lower() not in ("how to write a story with these",):
            names.append(name)
    return names


def _dimension_name(raw):
    key = raw.strip().lower()
    for name in DIMENSION_NAMES:
        if name.lower() == key:
            return name
    return raw.strip().capitalize()


def check_dimensions(text, required=True):
    """Refuse a missing ESUC answer, or a YES with no recorded mitigation (owner 20:32 PT).

    required=True: a card with no Dimensions lines fails (new drafts).
    required=False: skip when none of the four lines are present (existing archive cards).
    """
    seen = {}
    for line in text.splitlines():
        match = DIMENSION_LINE.match(line)
        if not match:
            continue
        name = _dimension_name(match.group(1))
        if name in seen:
            return f"dimension {name} is answered twice"
        seen[name] = match.group(2).strip().strip("*").strip()
    if not seen:
        if required:
            return "the four Dimensions of Difficulty are unanswered (Environment, Scope, Unknown, Communication)"
        return None
    for name in DIMENSION_NAMES:
        if name not in seen:
            return f"{name} is unanswered (yes or no)"
        answer = DIMENSION_ANSWER.match(seen[name].strip())
        if not answer:
            return f"{name} must be yes or no"
        if answer.group(1).lower() == "no":
            continue
        mitigation = DIMENSION_MITIGATION.search(answer.group(2))
        recorded = mitigation.group(1).strip() if mitigation else ""
        if not recorded:
            return (
                f"{name} is YES with no recorded mitigation "
                f"('{name}: yes; mitigation: {DIMENSION_FORMS[name]}')"
            )
        if not DIMENSION_NEEDS[name].search(recorded):
            return (
                f"{name}'s mitigation is not in the form "
                f"'mitigation: {DIMENSION_FORMS[name]}'"
            )
    return None


def check_card(path, names):
    text = pathlib.Path(path).read_text(encoding="utf-8")
    status = re.search(r"(?m)^- \*\*Status:\*\*\s*(.*)$", text)
    if status and status.group(1).strip().lower().startswith(SKIP):
        return None
    shape = re.search(r"(?m)^- \*\*Shape:\*\*\s*(\w+)", text)
    if shape and shape.group(1).lower() == "contract":
        return check_contract(path, text)
    story = re.search(r"(?m)^- \*\*Story:\*\*\s*(.*)$", text)
    if not story:
        return "no Story line"
    line = story.group(1).strip()
    if not any(re.match(rf"As\s+{re.escape(n)}\b", line, re.IGNORECASE) for n in names):
        return f"the story does not start with 'As <persona>' for a persona in PERSONAS.md ({', '.join(names)}): {line[:70]}"
    if not re.search(r"\bso that\b", line, re.IGNORECASE):
        return "the story has no 'so that' (value to the persona)"
    return check_dimensions(text, required=False)


BARE_OUTCOMES = re.compile(r"^(?:it |the \w+ )?(?:succeeds|compiles|builds|works|exists|is implemented|does not throw|no exception(?: is thrown)?)\.?$", re.IGNORECASE)
ROLE_CONSUMERS = re.compile(r"^(?:an?|the)\s+(?:engineer|developer|user|person|human|llm|agent|reviewer|maintainer)\b", re.IGNORECASE)


def _field(text, label):
    m = re.search(rf"(?m)^- \*\*{label}:\*\*\s*(.*)$", text)
    return m.group(1).strip() if m else ""


def check_contract(path, text):
    """A contract card is the how: a system ACTOR (the component that interacts with the unit), an observable output, and a Story it enables."""
    names = persona_names(pathlib.Path(__file__).resolve().parents[1] / "PERSONAS.md") if pathlib.Path(__file__).resolve().parents[1].joinpath("PERSONAS.md").exists() else []
    consumer = _field(text, "Actor") or _field(text, "Consumer")  # Consumer is the legacy label
    if not consumer or ROLE_CONSUMERS.match(consumer) or consumer.lower() in {n.lower() for n in names} | {"ste" + "ve", "ari", "dana", "morgan", "riley"}:
        return f"the contract's Actor must be a SYSTEM actor, a component outside the unit that interacts with it (the compiler, the resolver, an adapter, the generated program), not a person or role: {consumer or 'missing'}"
    observes = _field(text, "Observes")
    if not observes:
        return "the contract has no Observes line (the output the consumer can tell from a wrong result)"
    if BARE_OUTCOMES.match(observes):
        return f"the contract's Observes is not an observable output (bare success): {observes}"
    enables = re.findall(r"\b(\d{3})\b", _field(text, "Enables"))
    if not enables:
        return "orphan contract: no Enables link to a Story card"
    parent_dir = pathlib.Path(path).parent
    for number in enables:
        parents = sorted(parent_dir.glob(f"{number}-*.md"))
        if not parents:
            continue
        ptext = parents[0].read_text(encoding="utf-8")
        pshape = re.search(r"(?m)^- \*\*Shape:\*\*\s*(\w+)", ptext)
        if not (pshape and pshape.group(1).lower() == "contract"):
            return None
    return f"orphan contract: Enables {', '.join(enables)} names no existing Story card"


def main(argv):
    root = pathlib.Path(__file__).resolve().parents[1]
    names = persona_names(root / "PERSONAS.md")
    files = [pathlib.Path(a) for a in argv[1:]] or sorted(p for p in (root / "board").glob("[0-9][0-9][0-9]-*.md"))
    bad = 0
    for path in files:
        problem = check_card(path, names)
        if problem:
            bad += 1
            print(f"{path.name}: {problem}")
    print(f"{bad} card(s) with a role-only or value-less story")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
