"""Tests for P14: sum and average of the digits in a string."""

import importlib
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p14_digit_sum_and_average",
)


class DigitStatisticsTests(unittest.TestCase):
    def test_source_input_with_corrected_average(self) -> None:
        total, average = exercise.calculate_digit_statistics("hel123O4every093")

        self.assertEqual(total, 22)
        self.assertAlmostEqual(average, 22 / 7)

    def test_zero_digits_are_counted(self) -> None:
        self.assertEqual(exercise.calculate_digit_statistics("a0b0"), (0, 0.0))
        self.assertEqual(exercise.calculate_digit_statistics("10"), (1, 0.5))

    def test_no_digits_means_no_average(self) -> None:
        for text in ("", "hello", "O", "!@ #"):
            with self.subTest(text=text):
                self.assertEqual(exercise.calculate_digit_statistics(text), (0, None))

    def test_non_ascii_digits_are_ignored(self) -> None:
        # Superscript two, circled three and Arabic-Indic five.
        self.assertEqual(exercise.calculate_digit_statistics("²③٥"), (0, None))
        self.assertEqual(exercise.calculate_digit_statistics("a²5"), (5, 5.0))

    def test_signs_and_points_are_not_part_of_a_number(self) -> None:
        self.assertEqual(exercise.calculate_digit_statistics("-2.4"), (6, 3.0))

    def test_main_prints_sum_and_average(self) -> None:
        cases = {
            "hel123O4every093": "Sum: 22\nAvg: 3.14\n",
            "none": "Sum: 0\nAvg: unavailable (no digits found)\n",
        }
        for entered, expected in cases.items():
            with (
                self.subTest(entered=entered),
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
