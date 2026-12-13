"""Tests for P02: increasing and decreasing star pattern."""

import importlib
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p02_diamond_star_pattern",
)


class StarPatternTests(unittest.TestCase):
    def test_source_example(self) -> None:
        self.assertEqual(
            exercise.generate_star_pattern(5),
            [
                "*",
                "* *",
                "* * *",
                "* * * *",
                "* * * * *",
                "* * * *",
                "* * *",
                "* *",
                "*",
            ],
        )

    def test_single_star(self) -> None:
        self.assertEqual(exercise.generate_star_pattern(1), ["*"])

    def test_smallest_pattern_with_both_directions(self) -> None:
        self.assertEqual(exercise.generate_star_pattern(2), ["*", "* *", "*"])

    def test_zero_gives_no_rows(self) -> None:
        self.assertEqual(exercise.generate_star_pattern(0), [])

    def test_widest_row_is_not_repeated(self) -> None:
        cases = {3: [1, 2, 3, 2, 1], 6: [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]}
        for n, widths in cases.items():
            with self.subTest(n=n):
                rows = exercise.generate_star_pattern(n)

                self.assertEqual([row.count("*") for row in rows], widths)
                self.assertEqual(rows, [row.strip() for row in rows])

    def test_negative_width_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            exercise.generate_star_pattern(-1)

    def test_main_prints_one_row_per_line(self) -> None:
        with (
            patch("builtins.input", return_value="2"),
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        self.assertEqual(output.getvalue(), "*\n* *\n*\n")

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
