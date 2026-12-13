"""Tests for P07: repeated-digit series."""

import importlib
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p07_repeated_digit_series",
)

SOURCE_RESULT = ([2, 22, 222, 2222, 22222], 24690)


class RepeatedDigitSeriesTests(unittest.TestCase):
    def test_source_example(self) -> None:
        self.assertEqual(exercise.calculate_repeated_digit_series(5), SOURCE_RESULT)

    def test_first_terms(self) -> None:
        cases = {1: ([2], 2), 2: ([2, 22], 24)}
        for n, expected in cases.items():
            with self.subTest(n=n):
                self.assertEqual(exercise.calculate_repeated_digit_series(n), expected)

    def test_terms_beyond_fixed_width_integers(self) -> None:
        terms, total = exercise.calculate_repeated_digit_series(30)

        # Thirty 2s equal 2/9 of the number made of thirty 9s.
        self.assertEqual(terms[-1], 2 * (10**30 - 1) // 9)
        self.assertEqual(total, sum(terms))

    def test_fewer_than_one_term_is_rejected(self) -> None:
        for n in (0, -3):
            with self.subTest(n=n), self.assertRaises(ValueError):
                exercise.calculate_repeated_digit_series(n)

    @unittest.skipUnless(
        hasattr(exercise, "calculate_repeated_digit_series_by_repetition"),
        "solution-only alternative",
    )
    def test_string_repetition_alternative(self) -> None:
        alternative = exercise.calculate_repeated_digit_series_by_repetition

        self.assertEqual(alternative(5), SOURCE_RESULT)
        self.assertEqual(alternative(1), ([2], 2))
        with self.assertRaises(ValueError):
            alternative(0)

    def test_main_uses_the_source_output_format(self) -> None:
        cases = {
            "5": "2+22+222+2222+22222\nSum of above series is: 24690\n",
            "1": "2\nSum of above series is: 2\n",
        }
        for entered, expected in cases.items():
            with (
                self.subTest(n=entered),
                patch("builtins.input", return_value=entered),
                redirect_stdout(StringIO()) as output,
            ):
                exercise.main()

                self.assertEqual(output.getvalue(), expected)

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
