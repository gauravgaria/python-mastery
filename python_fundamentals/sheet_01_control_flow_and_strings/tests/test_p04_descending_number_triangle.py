"""Tests for P04: descending number triangle."""

import importlib
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p04_descending_number_triangle",
)


class NumberTriangleTests(unittest.TestCase):
    def test_source_example(self) -> None:
        self.assertEqual(
            exercise.generate_number_triangle(5),
            ["1", "2 1", "3 2 1", "4 3 2 1", "5 4 3 2 1"],
        )

    def test_single_row(self) -> None:
        self.assertEqual(exercise.generate_number_triangle(1), ["1"])

    def test_zero_gives_no_rows(self) -> None:
        self.assertEqual(exercise.generate_number_triangle(0), [])

    def test_two_digit_values_are_separated_by_one_space(self) -> None:
        rows = exercise.generate_number_triangle(11)

        self.assertEqual(len(rows), 11)
        self.assertEqual(rows[-1], "11 10 9 8 7 6 5 4 3 2 1")

    def test_negative_height_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            exercise.generate_number_triangle(-2)

    def test_main_prints_contiguous_rows(self) -> None:
        with (
            patch("builtins.input", return_value="3"),
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        self.assertEqual(output.getvalue(), "1\n2 1\n3 2 1\n")

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
