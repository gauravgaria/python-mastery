"""Tests for P15: keep only the digits of a string."""

import importlib
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p15_extract_digits",
)

CASES = {
    "I am 25 years and 10 months old": "2510",
    "id 007": "007",
    "9a8b7": "987",
    "3.14": "314",
    "no digits here": "",
    "": "",
    "x²③٥1": "1",  # Only ASCII digits count.
}


class ExtractDigitsTests(unittest.TestCase):
    def test_contract_cases(self) -> None:
        for text, expected in CASES.items():
            with self.subTest(text=text):
                self.assertEqual(exercise.extract_digits(text), expected)

    @unittest.skipUnless(
        hasattr(exercise, "extract_digits_with_join"),
        "solution-only alternative",
    )
    def test_join_alternative(self) -> None:
        for text, expected in CASES.items():
            with self.subTest(text=text):
                self.assertEqual(exercise.extract_digits_with_join(text), expected)

    def test_main_prints_the_digits(self) -> None:
        with (
            patch("builtins.input", return_value="I am 25 years and 10 months old"),
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        self.assertEqual(output.getvalue(), "2510\n")

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
