"""Tests for P03: centered star pyramid."""

import importlib
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p03_star_pyramid",
)

PYRAMID_OF_FIVE = [
    "        *",
    "      * * *",
    "    * * * * *",
    "  * * * * * * *",
    "* * * * * * * * *",
]


class StarPyramidTests(unittest.TestCase):
    def test_normalized_source_example(self) -> None:
        self.assertEqual(exercise.generate_star_pyramid(5), PYRAMID_OF_FIVE)

    def test_small_heights(self) -> None:
        cases = {0: [], 1: ["*"], 2: ["  *", "* * *"]}
        for n, rows in cases.items():
            with self.subTest(n=n):
                self.assertEqual(exercise.generate_star_pyramid(n), rows)

    def test_every_row_is_aligned_to_the_same_center(self) -> None:
        n = 8
        rows = exercise.generate_star_pyramid(n)

        self.assertEqual(len(rows), n)
        for number, row in enumerate(rows, start=1):
            with self.subTest(row=number):
                self.assertEqual(row.count("*"), 2 * number - 1)
                self.assertEqual(len(row) - len(row.lstrip()), 2 * (n - number))
                self.assertEqual(row, row.rstrip())
                self.assertEqual(row.lstrip(), " ".join("*" * (2 * number - 1)))

    def test_negative_height_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            exercise.generate_star_pyramid(-3)

    @unittest.skipUnless(
        hasattr(exercise, "generate_star_pyramid_with_repetition"),
        "solution-only alternative",
    )
    def test_repetition_alternative(self) -> None:
        alternative = exercise.generate_star_pyramid_with_repetition

        self.assertEqual(alternative(5), PYRAMID_OF_FIVE)
        self.assertEqual(alternative(0), [])
        with self.assertRaises(ValueError):
            alternative(-1)

    def test_main_prints_one_row_per_line(self) -> None:
        with (
            patch("builtins.input", return_value="2"),
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        self.assertEqual(output.getvalue(), "  *\n* * *\n")

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
