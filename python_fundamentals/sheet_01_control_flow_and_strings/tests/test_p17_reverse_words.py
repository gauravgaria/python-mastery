"""Tests for P17: reverse the words of a string."""

import importlib
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p17_reverse_words",
)

CASES = {
    "geeks quiz practice code": "code practice quiz geeks",
    "my name is laxmi": "laxmi is name my",
    "  hello \t  world \n": "world hello",
    "end. of, line!": "line! of, end.",
    "single": "single",
    "": "",
    "  \t ": "",
}


class ReverseWordsTests(unittest.TestCase):
    def test_contract_cases(self) -> None:
        for text, expected in CASES.items():
            with self.subTest(text=text):
                self.assertEqual(exercise.reverse_words(text), expected)

    @unittest.skipUnless(
        hasattr(exercise, "reverse_words_by_slicing"),
        "solution-only alternative",
    )
    def test_slicing_alternative(self) -> None:
        for text, expected in CASES.items():
            with self.subTest(text=text):
                self.assertEqual(exercise.reverse_words_by_slicing(text), expected)

    def test_main_prints_the_reversed_sentence(self) -> None:
        with (
            patch("builtins.input", return_value="my name is laxmi"),
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        self.assertEqual(output.getvalue(), "laxmi is name my\n")

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
