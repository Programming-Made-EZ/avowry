import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("check_story_persona", ROOT / "scripts" / "check-story-persona.py")
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

PERSONAS = """# Personas

## Ari: cold-start coding agent

text

## the mob (Riley): dogfood user
"""


def card(story, status="Ready"):
    return f"# T\n\n- **Status:** {status}\n- **Story:** {story}\n"


class StoryPersonaTests(unittest.TestCase):
    def verdict(self, text, status="Ready"):
        with tempfile.TemporaryDirectory() as tmp:
            personas = Path(tmp) / "PERSONAS.md"
            personas.write_text(PERSONAS, encoding="utf-8")
            path = Path(tmp) / "001-x.md"
            path.write_text(card(text, status), encoding="utf-8")
            return check.check_card(path, check.persona_names(personas))

    def test_persona_names_are_read_from_the_headings(self):
        with tempfile.TemporaryDirectory() as tmp:
            personas = Path(tmp) / "PERSONAS.md"
            personas.write_text(PERSONAS, encoding="utf-8")
            self.assertEqual(check.persona_names(personas), ["Ari", "Riley"])

    def test_a_story_naming_a_persona_with_a_so_that_passes(self):
        self.assertIsNone(self.verdict("As Ari, I want a phrase to compile, so that I can see it work in one attempt."))

    def test_a_role_only_story_is_rejected(self):
        self.assertIn("persona", self.verdict("As an engineer (or an LLM) writing Phrase, I want a phrase to compile, so that it works."))

    def test_a_story_without_a_so_that_is_rejected(self):
        self.assertIn("so that", self.verdict("As Ari, I want a phrase to compile."))

    def test_a_persona_named_only_later_in_the_sentence_is_rejected(self):
        self.assertIn("persona", self.verdict("As an engineer, I want what Ari wants, so that it works."))

    def test_done_superseded_and_withdrawn_cards_are_skipped(self):
        for status in ("Done 2026-10-26", "SUPERSEDED by 076", "WITHDRAWN 2026-10-26"):
            self.assertIsNone(self.verdict("As an engineer, I want x.", status=status))


def contract(consumer="the C# emitter", label="Actor", observes="an API project whose handler returns the declared status", enables="039", shape="Contract"):
    return (f"# C\n\n- **Status:** Ready\n- **Shape:** {shape}\n- **{label}:** {consumer}\n- **Given:** a resolved model\n"
            f"- **Observes:** {observes}\n- **Fails with:** AV333\n- **Invariants:** deterministic output\n- **Enables:** {enables}\n")


class ContractCardTests(unittest.TestCase):
    def verdict(self, text, target_shape="Story", target_exists=True):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            personas = tmp / "PERSONAS.md"
            personas.write_text(PERSONAS, encoding="utf-8")
            if target_exists:
                (tmp / "039-parent.md").write_text(card("As Ari, I want x, so that y.").replace("- **Status:** Ready", f"- **Status:** Ready\n- **Shape:** {target_shape}"), encoding="utf-8")
            path = tmp / "040-contract.md"
            path.write_text(text, encoding="utf-8")
            return check.check_card(path, check.persona_names(personas))

    def test_a_contract_naming_a_component_an_observation_and_a_story_passes(self):
        self.assertIsNone(self.verdict(contract()))

    def test_a_contract_that_enables_nothing_is_an_orphan(self):
        self.assertIn("orphan", self.verdict(contract(enables="")))

    def test_a_contract_whose_enabled_card_is_missing_is_an_orphan(self):
        self.assertIn("orphan", self.verdict(contract(), target_exists=False))

    def test_a_contract_that_enables_only_another_contract_is_an_orphan(self):
        self.assertIn("orphan", self.verdict(contract(), target_shape="Contract"))

    def test_a_bare_success_observation_is_rejected(self):
        for bare in ("it succeeds", "no exception is thrown", "it compiles", "it does not throw"):
            with self.subTest(bare=bare):
                self.assertIn("observable", self.verdict(contract(observes=bare)))

    def test_a_person_or_role_as_the_consumer_is_rejected(self):
        for who in ("an engineer", "Ari", "a user", "the developer"):
            with self.subTest(who=who):
                self.assertIn("component", self.verdict(contract(consumer=who)))

    def test_the_legacy_consumer_label_is_still_accepted(self):
        self.assertIsNone(self.verdict(contract(label="Consumer")))

    def test_a_contract_with_no_actor_line_is_rejected_naming_actor(self):
        text = contract().replace("- **Actor:** the C# emitter\n", "")
        self.assertIn("Actor", self.verdict(text))

    def test_a_contract_missing_observes_is_rejected(self):
        text = contract().replace("- **Observes:** an API project whose handler returns the declared status\n", "")
        self.assertIn("Observes", self.verdict(text))


DIMENSIONS_ALL_NO = (
    "- **Environment:** no\n"
    "- **Scope:** no\n"
    "- **Unknown:** no\n"
    "- **Communication:** no\n"
)


class DimensionsOfDifficultyTests(unittest.TestCase):
    """Owner ruling 2026-11-30 20:32 PT: Ready check refuses a missing ESUC answer and a yes with no fix."""

    def verdict(self, extra):
        with tempfile.TemporaryDirectory() as tmp:
            personas = Path(tmp) / "PERSONAS.md"
            personas.write_text(PERSONAS, encoding="utf-8")
            path = Path(tmp) / "166-x.md"
            path.write_text(
                card("As Ari, I want a phrase to compile, so that I can see it work in one attempt.") + extra,
                encoding="utf-8",
            )
            return check.check_card(path, check.persona_names(personas))

    def test_a_card_missing_a_dimensions_answer_is_refused(self):
        extra = (
            "\n- **Environment:** no\n"
            "- **Scope:** no\n"
            "- **Unknown:** no\n"
        )
        found = self.verdict(extra)
        self.assertIsNotNone(found)
        self.assertIn("Communication", found)

    def test_a_yes_with_no_fix_is_refused(self):
        extra = "\n" + DIMENSIONS_ALL_NO.replace(
            "- **Environment:** no\n",
            "- **Environment:** yes\n",
        )
        found = self.verdict(extra)
        self.assertIsNotNone(found)
        joined = found.lower()
        self.assertTrue("mitigation" in joined or "fix" in joined, found)

    def test_four_no_answers_pass(self):
        self.assertIsNone(self.verdict("\n" + DIMENSIONS_ALL_NO))

    def test_a_live_card_with_no_dimensions_lines_is_left_for_the_next_refinement(self):
        # TWA D258: existing archive cards are rewritten when next refined; check_card uses required=False.
        self.assertIsNone(self.verdict(""))

    def test_four_yes_answers_with_the_fixed_forms_pass(self):
        extra = (
            "\n- **Environment:** yes; mitigation: escalated to Dispatch\n"
            "- **Scope:** yes; mitigation: split into #12, #13\n"
            "- **Unknown:** yes; mitigation: spike #14\n"
            "- **Communication:** yes; mitigation: synchronous: Morgan joins the refinement call\n"
        )
        self.assertIsNone(self.verdict(extra))

    def test_a_yes_whose_mitigation_has_trailing_junk_is_refused(self):
        extra = (
            "\n- **Environment:** no\n"
            "- **Scope:** no\n"
            "- **Unknown:** yes; mitigation: spike #12junk\n"
            "- **Communication:** no\n"
        )
        found = self.verdict(extra)
        self.assertIsNotNone(found)
        self.assertIn("mitigation", found.lower())

    def test_scope_mitigation_needs_two_issue_numbers(self):
        extra = (
            "\n- **Environment:** no\n"
            "- **Scope:** yes; mitigation: split into #12\n"
            "- **Unknown:** no\n"
            "- **Communication:** no\n"
        )
        found = self.verdict(extra)
        self.assertIsNotNone(found)
        self.assertIn("Scope", found)


if __name__ == "__main__":
    unittest.main()

