"""Tests for P12: insert a string at the midpoint of another."""

import importlib
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p12_insert_string_at_middle",
)


class InsertAtMiddleTests(unittest.TestCase):
    def test_source_example(self) -> None:
        self.assertEqual(exercise.insert_at_middle("campusx", "data"), "camdatapusx")

    def test_even_length_splits_in_half(self) -> None:
        self.assertEqual(exercise.insert_at_middle("abcd", "XY"), "abXYcd")

    def test_odd_length_uses_the_floor_midpoint(self) -> None:
        cases = {("abc", "-"): "a-bc", ("a", "b"): "ba"}
        for (first, second), expected in cases.items():
            with self.subTest(first=first):
                self.assertEqual(exercise.insert_at_middle(first, second), expected)

    def test_empty_strings(self) -> None:
        cases = {("", "data"): "data", ("campus", ""): "campus", ("", ""): ""}
        for (first, second), expected in cases.items():
            with self.subTest(first=first, second=second):
                self.assertEqual(exercise.insert_at_middle(first, second), expected)

    def test_spaces_are_ordinary_characters(self) -> None:
        self.assertEqual(exercise.insert_at_middle("a  b", "_"), "a _ b")

    def test_main_reads_both_strings(self) -> None:
        with (
            patch("builtins.input", side_effect=["campusx", "data"]),
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        self.assertEqual(output.getvalue(), "camdatapusx\n")

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
