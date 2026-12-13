"""Tests for P18: uncommon words of two sentences."""

import importlib
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p18_uncommon_words",
)

CASES = {
    ("apple banana mango", "banana fruits mango"): ["apple", "fruits"],
    ("apple apple", "banana"): ["banana"],  # Repeated in one sentence.
    ("s s x", "y"): ["x", "y"],
    ("a b", "b a"): [],
    ("zebra apple", "mango"): ["zebra", "apple", "mango"],  # Not sorted.
    ("", ""): [],
    ("", "a b a"): ["b"],
    ("  one \t two ", "two"): ["one"],
}


class UncommonWordsTests(unittest.TestCase):
    def test_contract_cases(self) -> None:
        for (first, second), expected in CASES.items():
            with self.subTest(first=first, second=second):
                self.assertEqual(
                    exercise.find_uncommon_words(first, second), expected
                )

    @unittest.skipUnless(
        hasattr(exercise, "find_uncommon_words_with_counter"),
        "solution-only alternative",
    )
    def test_counter_alternative(self) -> None:
        alternative = exercise.find_uncommon_words_with_counter

        for (first, second), expected in CASES.items():
            with self.subTest(first=first, second=second):
                self.assertEqual(alternative(first, second), expected)

    def test_main_prints_the_list(self) -> None:
        with (
            patch(
                "builtins.input",
                side_effect=["apple banana mango", "banana fruits mango"],
            ),
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        self.assertEqual(output.getvalue(), "['apple', 'fruits']\n")

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
