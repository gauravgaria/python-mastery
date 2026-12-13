"""Tests for P01: reverse number pattern."""

import importlib
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p01_reverse_number_pattern",
)


class ReversePatternTests(unittest.TestCase):
    def test_source_example(self) -> None:
        self.assertEqual(
            exercise.generate_reverse_pattern(5),
            ["5 4 3 2 1", "4 3 2 1", "3 2 1", "2 1", "1"],
        )

    def test_single_row(self) -> None:
        self.assertEqual(exercise.generate_reverse_pattern(1), ["1"])

    def test_zero_gives_no_rows(self) -> None:
        self.assertEqual(exercise.generate_reverse_pattern(0), [])

    def test_two_digit_values_are_separated_by_one_space(self) -> None:
        rows = exercise.generate_reverse_pattern(10)

        self.assertEqual(len(rows), 10)
        self.assertEqual(rows[0], "10 9 8 7 6 5 4 3 2 1")
        self.assertEqual(rows[-1], "1")

    def test_negative_height_is_rejected(self) -> None:
        for n in (-1, -5):
            with self.subTest(n=n), self.assertRaises(ValueError):
                exercise.generate_reverse_pattern(n)

    def test_main_prints_one_row_per_line(self) -> None:
        with (
            patch("builtins.input", return_value="3"),
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        self.assertEqual(output.getvalue(), "3 2 1\n2 1\n1\n")

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
