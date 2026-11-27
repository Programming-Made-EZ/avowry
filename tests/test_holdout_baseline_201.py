import hashlib
import importlib.util
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "convert-holdout-to-avow.py"
MAKE_SCRIPT = ROOT / "scripts" / "make-holdout-tasks.py"
HASHES = ROOT / "bench" / "holdout-hashes.txt"
VERDICT = ROOT / "docs" / "results" / "verdict-2026-10-28.md"
BENCH_README = ROOT / "bench" / "README.md"
UNSEALED = ROOT / "bench" / "holdouts-unsealed"

# The three D36 lines, copied byte-for-byte from bench/holdout-hashes.txt (public).
D36_LINES = (
    "H1 write 3bf0847e85a82956d8f78d3bde38c231da6533b1e2f95c15f66a750057d42ec1",
    "H2 modify 9d4b1e8ca2cb7dcd1780bc6a4acaee2571b2f12830811d9a1ec4f3f585c17fc5",
    "H3 write e29a752e6353aa94ce49c01c551eb4285bacdf86d7428b1c63469332110faaaf",
)
HASH_LINE = re.compile(r"^(H[0-9]+) (write|modify) ([0-9a-f]{64})$")
HEADING_LINE = re.compile(r"^#{1,6}[ \t]")
OLD_HEADING = re.compile(r"^### start\.phrase[ \t]*$", re.M)
OLD_FENCE = re.compile(r"^```[ \t]*phrase[ \t]*$", re.M)
OLD_DECLARATION = re.compile(r"^[ \t]*phrase[ \t]+\"", re.M)
SYNTH_NONCE = "SYNTH-201-NONCE"
PROSE_WITH_WORD = (
    "Update the greeting so a short phrase of welcome is returned; "
    "this deliberately long prose line verifies that the word in narrative is left unchanged."
)


def load_converter():
    spec = importlib.util.spec_from_file_location("convert_holdout_to_avow", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_make_holdout():
    spec = importlib.util.spec_from_file_location("make_holdout_tasks", MAKE_SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_converter(*args, cwd=None):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *[str(a) for a in args]],
        cwd=str(cwd or ROOT),
        capture_output=True,
        text=True,
    )


def hash_entries_under(text: str, title_substr: str) -> list[tuple[str, str, str]]:
    collecting = False
    saw_heading = False
    entries: list[tuple[str, str, str]] = []
    for line in text.splitlines():
        if HEADING_LINE.match(line):
            lower = line.lower()
            if title_substr.lower() in lower:
                collecting = True
                saw_heading = True
                continue
            if collecting and "baseline" in lower:
                collecting = False
            continue
        if not collecting:
            continue
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        match = HASH_LINE.fullmatch(line)
        if match is None:
            continue
        entries.append((match.group(1), match.group(2), match.group(3)))
    if not saw_heading:
        raise AssertionError(f"no heading names {title_substr!r}")
    return entries


def synthetic_old_language_holdout() -> str:
    return f"""<!-- nonce: {SYNTH_NONCE} -->
# Holdout task H9: synthetic greeter

## Header (exactly these keys, one per line)

- **id:** H9
- **kind:** modify
- **fits_no_pattern:** false
- **why_it_fits_no_pattern:** n/a
- **libraries:** ASP.NET Core minimal API

## The task, in plain words (neutral)
{PROSE_WITH_WORD}

Blank names are invalid, and callers must receive the failure code described below.

## Observable outcomes (the cases both arms are judged by)

Every case is observed by the caller, including the failure path.

```json
[
  {{ "name": "greets Ada", "given": {{ "name": "Ada" }}, "when": "called", "then": {{ "returns": "hello Ada" }} }},
  {{ "name": "rejects blank name", "given": {{ "name": "" }}, "when": "called", "then": {{ "fails_with": "MissingName" }} }}
]
```

## Starting code (modify tasks only; delete this section for write tasks)

### start.phrase
```phrase
module Greeter

phrase "greet {{name: Text}}" -> Text
  native csharp
    return "hello " + name;

phrase "reject blank {{name: Text}}"
  fails with MissingName
  native csharp
    return;

phrase "build greeting {{name: Text}}" -> Text
  steps
    reject blank name
    greet name
```

### start.cs
```csharp
namespace Greeter;

public static class GreeterEndpoint
{{
    public static string Greet(string name) => "hello " + name;
}}
```

### The change requested
Change the endpoint to return an enthusiastic friendly greeting and reject blank values with `MissingName`.

The outcomes above are the complete behavior expected after the change.
"""


def synthetic_nothing_to_convert_crlf() -> bytes:
    text = """<!-- nonce: SYNTH-201-IDENTITY -->
# Holdout task H8: identity write

## Header (exactly these keys, one per line)

- **id:** H8
- **kind:** write
- **fits_no_pattern:** false
- **why_it_fits_no_pattern:** n/a
- **libraries:** ASP.NET Core minimal API

## The task, in plain words (neutral)
Write a tiny greeting that returns a short phrase of welcome; nothing here is a declaration, heading or fence to convert.

## Observable outcomes (the cases both arms are judged by)

```json
[
  { "name": "greets Ada", "given": { "name": "Ada" }, "when": "called", "then": { "returns": "hello Ada" } }
]
```
"""
    return text.replace("\n", "\r\n").encode("utf-8")


def assert_output_has_counts_only(test: unittest.TestCase, result: subprocess.CompletedProcess, source: str) -> None:
    combined = (result.stdout or "") + (result.stderr or "")
    test.assertNotIn(SYNTH_NONCE, combined)
    test.assertNotIn("SYNTH-201-IDENTITY", combined)
    for line in source.splitlines():
        stripped = line.strip()
        if stripped:
            test.assertNotIn(stripped, combined)
    test.assertTrue((result.stdout or "").strip(), "converter must print counts")
    for line in (result.stdout or "").splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        test.assertRegex(stripped, r"\d+")
        test.assertNotIn("```", stripped)
        test.assertNotIn("###", stripped)


class ConvertHoldoutToAvowTests(unittest.TestCase):
    def setUp(self):
        self.converter = load_converter()

    def test_converts_declaration_keyword_heading_and_fence(self):
        # Given a synthetic holdout in the old language (invented; never a real holdout)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = synthetic_old_language_holdout()
            src = root / "H9-modify.md"
            dst = root / "H9-converted.md"
            src.write_text(source, encoding="utf-8", newline="\n")

            # When the converter writes to an output path
            result = run_converter(src, dst, cwd=root)

            # Then the declaration keyword, start heading and fence match card 199
            self.assertEqual(0, result.returncode, result.stderr or result.stdout)
            self.assertEqual(source, src.read_text(encoding="utf-8"))
            converted = dst.read_text(encoding="utf-8")
            self.assertIn("### start.avowry", converted)
            self.assertNotIn("### start.phrase", converted)
            self.assertIn("```avowry", converted)
            self.assertNotIn("```phrase", converted)
            self.assertIn('avow to "greet {name: Text}"', converted)
            self.assertIn('avow to "reject blank {name: Text}"', converted)
            self.assertIn('avow to "build greeting {name: Text}"', converted)
            self.assertNotIn('phrase "greet {name: Text}"', converted)
            self.assertNotIn('phrase "reject blank {name: Text}"', converted)
            self.assertNotIn('phrase "build greeting {name: Text}"', converted)
            self.assertIn("### start.cs", converted)
            self.assertIn("```csharp", converted)
            assert_output_has_counts_only(self, result, source)
            self.assertRegex(result.stdout, r"3")

    def test_leaves_prose_containing_the_word_unchanged(self):
        # Given synthetic holdout-format prose that uses the old word as English
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = synthetic_old_language_holdout()
            src = root / "H9-modify.md"
            dst = root / "H9-converted.md"
            src.write_text(source, encoding="utf-8", newline="\n")

            # When the converter runs
            result = run_converter(src, dst, cwd=root)

            # Then the narrative sentence is byte-for-byte the same
            self.assertEqual(0, result.returncode, result.stderr or result.stdout)
            converted = dst.read_text(encoding="utf-8")
            self.assertIn(PROSE_WITH_WORD, converted)
            self.assertNotIn("avow to of welcome", converted)

    def test_file_with_nothing_to_convert_is_byte_identical_including_crlf(self):
        # Given a write-task holdout whose bytes use CRLF and have nothing to convert
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            payload = synthetic_nothing_to_convert_crlf()
            path = root / "H8-write.md"
            path.write_bytes(payload)

            # When the converter rewrites that file in place
            result = run_converter(path, cwd=root)

            # Then every byte, including CR, is unchanged
            self.assertEqual(0, result.returncode, result.stderr or result.stdout)
            self.assertEqual(payload, path.read_bytes())
            assert_output_has_counts_only(self, result, payload.decode("utf-8"))
            self.assertRegex(result.stdout, r"\b0\b")

    def test_refuses_a_path_tracked_by_git(self):
        # Given a temporary git repository with the synthetic holdout tracked
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=repo, check=True, capture_output=True)
            tracked = repo / "H9-modify.md"
            source = synthetic_old_language_holdout()
            tracked.write_text(source, encoding="utf-8", newline="\n")
            subprocess.run(["git", "-C", str(repo), "add", "-A"], check=True, capture_output=True)
            before = tracked.read_bytes()

            # When the converter is asked to convert that tracked path
            result = run_converter(tracked, cwd=repo)

            # Then it refuses and leaves the file bytes unchanged
            self.assertNotEqual(0, result.returncode)
            self.assertEqual(before, tracked.read_bytes())
            combined = (result.stdout or "") + (result.stderr or "")
            for line in source.splitlines():
                stripped = line.strip()
                if stripped:
                    self.assertNotIn(stripped, combined)

    def test_prints_counts_only_and_no_input_line(self):
        # Given the synthetic old-language holdout
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = synthetic_old_language_holdout()
            src = root / "H9-modify.md"
            dst = root / "H9-converted.md"
            src.write_text(source, encoding="utf-8", newline="\n")

            # When the converter prints its report
            result = run_converter(src, dst, cwd=root)

            # Then the report is counts, and no input line appears
            self.assertEqual(0, result.returncode, result.stderr or result.stdout)
            assert_output_has_counts_only(self, result, source)

    def test_converted_synthetic_parses_as_modify_through_parse_holdout(self):
        # Given the converter has rewritten the synthetic holdout
        make_holdout = load_make_holdout()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = synthetic_old_language_holdout()
            src = root / "H9-modify.md"
            dst = root / "H9-converted.md"
            src.write_text(source, encoding="utf-8", newline="\n")
            result = run_converter(src, dst, cwd=root)
            self.assertEqual(0, result.returncode, result.stderr or result.stdout)

            # When make-holdout-tasks parse_holdout reads the converted file
            task_id, kind, task_text, libraries, start_phrase, start_csharp, outcomes, change = (
                make_holdout.parse_holdout(dst)
            )

            # Then it is a modify task with both start blocks
            self.assertEqual("H9", task_id)
            self.assertEqual("modify", kind)
            self.assertEqual("ASP.NET Core minimal API", libraries)
            self.assertIsNotNone(start_phrase)
            self.assertIsNotNone(start_csharp)
            self.assertIn("avow to", start_phrase)
            self.assertNotIn("phrase \"", start_phrase)
            self.assertIn(PROSE_WITH_WORD, task_text)
            self.assertEqual(2, len(outcomes))
            self.assertIsNotNone(change)


class HoldoutHashFileTests(unittest.TestCase):
    def test_d36_hash_lines_are_byte_identical_under_baseline_1(self):
        # Given the public holdout hash list
        text = HASHES.read_text(encoding="utf-8")

        # When baseline 1 is read
        entries = hash_entries_under(text, "baseline 1")
        lines = text.splitlines()

        # Then the three D36 lines are still those exact bytes, under that heading
        for raw in D36_LINES:
            self.assertIn(raw, lines)
        expected = [HASH_LINE.fullmatch(raw).groups() for raw in D36_LINES]
        self.assertEqual(expected, entries)

    def test_baseline_2_has_exactly_h1_write_h2_modify_h3_write_with_64_hex(self):
        # Given the public holdout hash list
        text = HASHES.read_text(encoding="utf-8")

        # When baseline 2 is read
        entries = hash_entries_under(text, "baseline 2")

        # Then it is exactly H1 write, H2 modify, H3 write, each a 64-hex digest
        self.assertEqual(["H1", "H2", "H3"], [item[0] for item in entries])
        self.assertEqual(["write", "modify", "write"], [item[1] for item in entries])
        self.assertEqual(3, len(entries))
        for task_id, kind, digest in entries:
            self.assertEqual(64, len(digest), task_id)
            self.assertRegex(digest, r"^[0-9a-f]{64}$")
            self.assertIn(kind, {"write", "modify"})

    def test_baseline_2_h1_and_h3_equal_baseline_1_and_h2_differs(self):
        # Given both baseline sections
        text = HASHES.read_text(encoding="utf-8")
        baseline_1 = {task_id: (kind, digest) for task_id, kind, digest in hash_entries_under(text, "baseline 1")}
        baseline_2 = {task_id: (kind, digest) for task_id, kind, digest in hash_entries_under(text, "baseline 2")}

        # When H1, H2 and H3 are compared across baselines
        # Then H1 and H3 keep the D36 digest; H2's converted digest differs
        self.assertEqual(baseline_1["H1"], baseline_2["H1"])
        self.assertEqual(baseline_1["H3"], baseline_2["H3"])
        self.assertEqual(baseline_1["H1"][1], D36_LINES[0].split()[-1])
        self.assertEqual(baseline_1["H3"][1], D36_LINES[2].split()[-1])
        self.assertNotEqual(baseline_1["H2"][1], baseline_2["H2"][1])
        self.assertEqual("modify", baseline_2["H2"][0])


class LocalUnsealedHoldoutTests(unittest.TestCase):
    def test_each_unsealed_h_md_matches_baseline_2_and_has_no_old_language(self):
        # Given the local unsealed copies, when that folder exists under the repository root
        if not UNSEALED.is_dir():
            self.skipTest(
                "bench/holdouts-unsealed is absent under the repository root; "
                "the converted-holdout hash check is local-only"
            )

        make_holdout = load_make_holdout()
        text = HASHES.read_text(encoding="utf-8")
        baseline_2 = {task_id: (kind, digest) for task_id, kind, digest in hash_entries_under(text, "baseline 2")}
        files = sorted(UNSEALED.glob("H*.md"))
        self.assertTrue(files, "bench/holdouts-unsealed has no H*.md files")

        old_heading = 0
        old_fence = 0
        old_decl = 0
        for path in files:
            ident = re.match(r"(H[0-9]+)", path.name)
            self.assertIsNotNone(ident, path.name)
            task_id = ident.group(1)
            self.assertIn(task_id, baseline_2, path.name)
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            print(f"{task_id} {digest}")
            self.assertEqual(baseline_2[task_id][1], digest, f"{path.name} hash does not match baseline 2")

            body = path.read_text(encoding="utf-8")
            n_heading = len(OLD_HEADING.findall(body))
            n_fence = len(OLD_FENCE.findall(body))
            n_decl = len(OLD_DECLARATION.findall(body))
            old_heading += n_heading
            old_fence += n_fence
            old_decl += n_decl
            self.assertEqual(0, n_heading, f"{path.name} old heading")
            self.assertEqual(0, n_fence, f"{path.name} old fence language")
            self.assertEqual(0, n_decl, f"{path.name} old declaration keyword")

            try:
                parsed = make_holdout.parse_holdout(path)
            except Exception as exc:
                self.fail(f"{path.name} parse_holdout raised {type(exc).__name__}")
            self.assertEqual(task_id, parsed[0])
            self.assertEqual(baseline_2[task_id][0], parsed[1])

        print(
            f"files={len(files)} old_heading={old_heading} old_fence={old_fence} old_decl={old_decl}"
        )


class BaselineDocsTests(unittest.TestCase):
    def test_verdict_and_bench_readme_name_baseline_1_and_do_not_compare_rows(self):
        # Given the published verdict and the bench README
        for path in (VERDICT, BENCH_README):
            text = path.read_text(encoding="utf-8")
            lower = text.lower()
            relative = path.relative_to(ROOT).as_posix()

            # When a reader looks for the baseline labels
            # Then both files name baseline 1 and say baseline 1 and baseline 2 rows are not compared
            self.assertIn("baseline 1", lower, relative)
            self.assertIn("baseline 2", lower, relative)
            self.assertTrue(
                "not compared" in lower or "never compared" in lower,
                f"{relative} must say baseline 1 and baseline 2 rows are not compared",
            )


if __name__ == "__main__":
    unittest.main()
