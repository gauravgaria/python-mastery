"""Tests for P19: position of a word in a sentence."""

import ast
import importlib
import inspect
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p19_find_word_position",
)

SENTENCE = "We can learn data science through campusx mentorship program."


class WordPositionTests(unittest.TestCase):
    def test_source_example(self) -> None:
        self.assertEqual(exercise.find_word_position(SENTENCE, "campusx"), 7)

    def test_first_and_repeated_matches(self) -> None:
        self.assertEqual(exercise.find_word_position("a b a b", "a"), 1)
        self.assertEqual(exercise.find_word_position("a b a b", "b"), 2)

    def test_missing_word(self) -> None:
        cases = (
            ("", "word"),
            (SENTENCE, "python"),
            ("category concatenate", "cat"),  # Part of a word is not a match.
            (SENTENCE, "program"),  # The last token is "program."
        )
        for sentence, target in cases:
            with self.subTest(sentence=sentence, target=target):
                self.assertEqual(exercise.find_word_position(sentence, target), -1)

    def test_punctuation_is_part_of_a_word(self) -> None:
        self.assertEqual(exercise.find_word_position(SENTENCE, "program."), 9)

    def test_match_is_case_sensitive(self) -> None:
        self.assertEqual(exercise.find_word_position("Cat cat", "cat"), 2)

    def test_any_whitespace_separates_words(self) -> None:
        self.assertEqual(exercise.find_word_position("  one \t\n two ", "two"), 2)

    def test_target_that_is_not_one_word_is_rejected(self) -> None:
        for target in ("", "   ", "two words", " cat "):
            with self.subTest(target=target), self.assertRaises(ValueError):
                exercise.find_word_position(SENTENCE, target)

    def test_find_and_index_methods_are_not_used(self) -> None:
        tree = ast.parse(inspect.getsource(exercise))
        attributes = {
            node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute)
        }

        self.assertEqual(attributes & {"find", "index", "rfind", "rindex"}, set())

    def test_main_reports_the_position_or_absence(self) -> None:
        cases = {
            "campusx": "Location of the word is 7.\n",
            "python": "Word not found.\n",
        }
        for target, expected in cases.items():
            with (
                self.subTest(target=target),
                patch("builtins.input", side_effect=[SENTENCE, target]),
                redirect_stdout(StringIO()) as output,
            ):
                exercise.main()

                self.assertEqual(output.getvalue(), expected)

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
