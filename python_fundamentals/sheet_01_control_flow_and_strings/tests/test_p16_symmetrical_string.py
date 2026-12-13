"""Tests for P16: symmetrical string."""

import importlib
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p16_symmetrical_string",
)

CASES = {
    "khokho": True,  # Source example: symmetrical, not a palindrome.
    "abab": True,
    "aaaa": True,  # Both symmetrical and a palindrome.
    "": True,
    "a a ": True,  # Spaces are characters too.
    "abba": False,  # A palindrome that is not symmetrical.
    "aba": False,
    "a": False,
    "khokhok": False,
    "Abab": False,
}


class SymmetricalStringTests(unittest.TestCase):
    def test_contract_cases(self) -> None:
        for text, expected in CASES.items():
            with self.subTest(text=text):
                self.assertIs(exercise.is_symmetrical(text), expected)

    @unittest.skipUnless(
        hasattr(exercise, "is_symmetrical_by_index"),
        "solution-only alternative",
    )
    def test_index_alternative(self) -> None:
        for text, expected in CASES.items():
            with self.subTest(text=text):
                self.assertIs(exercise.is_symmetrical_by_index(text), expected)

    def test_main_describes_the_result(self) -> None:
        cases = {
            "khokho": "The entered string is symmetrical\n",
            "abba": "The entered string is not symmetrical\n",
        }
        for entered, expected in cases.items():
            with (
                self.subTest(entered=entered),
                patch("builtins.input", return_value=entered),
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
