"""Tests for P20: remove duplicate characters."""

import importlib
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p20_remove_duplicate_characters",
)

CASES = {
    "programming": "progamin",
    "banana": "ban",
    "cbacba": "cba",  # First-appearance order, not sorted.
    "AaAa": "Aa",
    "a  b!!": "a b!",
    "abc": "abc",
    "aaaa": "a",
    "": "",
    "ééè": "éè",
}


class RemoveDuplicateTests(unittest.TestCase):
    def test_contract_cases(self) -> None:
        for text, expected in CASES.items():
            with self.subTest(text=text):
                self.assertEqual(exercise.remove_duplicate_characters(text), expected)

    @unittest.skipUnless(
        hasattr(exercise, "remove_duplicate_characters_with_dict"),
        "solution-only alternative",
    )
    def test_dict_alternative(self) -> None:
        alternative = exercise.remove_duplicate_characters_with_dict

        for text, expected in CASES.items():
            with self.subTest(text=text):
                self.assertEqual(alternative(text), expected)

    def test_main_prints_the_result(self) -> None:
        with (
            patch("builtins.input", return_value="programming"),
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        self.assertEqual(output.getvalue(), "progamin\n")

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
