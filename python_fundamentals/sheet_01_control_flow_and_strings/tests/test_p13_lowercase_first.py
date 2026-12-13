"""Tests for P13: lower-case characters first."""

import importlib
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p13_lowercase_first",
)


class LowercaseFirstTests(unittest.TestCase):
    def test_source_example(self) -> None:
        self.assertEqual(exercise.arrange_lowercase_first("PyNaTive"), "yaivePNT")

    def test_order_is_kept_and_not_sorted(self) -> None:
        self.assertEqual(exercise.arrange_lowercase_first("DcBa"), "caDB")

    def test_single_case_and_empty_input_are_unchanged(self) -> None:
        for text in ("", "zyx", "ZYX", "a", "A"):
            with self.subTest(text=text):
                self.assertEqual(exercise.arrange_lowercase_first(text), text)

    def test_characters_other_than_ascii_letters_are_rejected(self) -> None:
        for text in (" ", "ab cd", "ab1", "a-B", "é", "É", "Ａ"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                exercise.arrange_lowercase_first(text)

    def test_main_prints_the_rearranged_string(self) -> None:
        with (
            patch("builtins.input", return_value="PyNaTive"),
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        self.assertEqual(output.getvalue(), "yaivePNT\n")

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
