"""Tests for P05: power series summation."""

import importlib
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p05_power_series_sum",
)

# (x, n, expected sum), worked out by hand from the series definition.
CASES = (
    (2.0, 3, 17 / 3),
    (5.0, 2, 13.5),  # The first term is 1, not x.
    (0.0, 5, 1.0),
    (1.0, 4, 25 / 12),
    (-2.0, 3, 1 / 3),
    (0.5, 3, 1 + 0.125 + 0.125 / 3),
)


class PowerSeriesTests(unittest.TestCase):
    def test_known_sums(self) -> None:
        for x, n, expected in CASES:
            with self.subTest(x=x, n=n):
                self.assertAlmostEqual(exercise.calculate_series_sum(x, n), expected)

    def test_one_term_is_exactly_one(self) -> None:
        for x in (-3.0, 0.0, 2.0, 100.0):
            with self.subTest(x=x):
                self.assertEqual(exercise.calculate_series_sum(x, 1), 1.0)

    def test_integer_x_gives_a_float(self) -> None:
        self.assertIsInstance(exercise.calculate_series_sum(2, 1), float)

    def test_fewer_than_one_term_is_rejected(self) -> None:
        for n in (0, -1):
            with self.subTest(n=n), self.assertRaises(ValueError):
                exercise.calculate_series_sum(2.0, n)

    @unittest.skipUnless(
        hasattr(exercise, "calculate_series_sum_incremental"),
        "solution-only alternative",
    )
    def test_incremental_power_alternative(self) -> None:
        alternative = exercise.calculate_series_sum_incremental

        for x, n, expected in CASES:
            with self.subTest(x=x, n=n):
                self.assertAlmostEqual(alternative(x, n), expected)
        with self.assertRaises(ValueError):
            alternative(2.0, 0)

    def test_main_reads_x_then_n(self) -> None:
        with (
            patch("builtins.input", side_effect=["2", "3"]),
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        self.assertEqual(output.getvalue(), "Sum of the series: 5.666667\n")

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
