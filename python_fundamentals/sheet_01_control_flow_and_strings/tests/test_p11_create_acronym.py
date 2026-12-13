"""Tests for P11: create an acronym."""

import importlib
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p11_create_acronym",
)

CASES = {
    "Data science mentorship program": "DSMP",
    "  portable   network\tgraphics\n": "PNG",
    "python": "P",
    "Read The Manual": "RTM",
    "top 10 list": "T1L",
    "state-of-the-art (draft)": "S(",  # Punctuation gets no special treatment.
    "": "",
    "   \t\n ": "",
}


class AcronymTests(unittest.TestCase):
    def test_contract_cases(self) -> None:
        for text, expected in CASES.items():
            with self.subTest(text=text):
                self.assertEqual(exercise.create_acronym(text), expected)

    @unittest.skipUnless(
        hasattr(exercise, "create_acronym_with_join"),
        "solution-only alternative",
    )
    def test_join_alternative(self) -> None:
        for text, expected in CASES.items():
            with self.subTest(text=text):
                self.assertEqual(exercise.create_acronym_with_join(text), expected)

    def test_main_prints_the_acronym(self) -> None:
        with (
            patch("builtins.input", return_value="Data science mentorship program"),
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        self.assertEqual(output.getvalue(), "DSMP\n")

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
