"""Tests for P06: natural logarithm approximation."""

import ast
import importlib
import inspect
import math
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p06_natural_log_approximation",
)


class NaturalLogTests(unittest.TestCase):
    def test_log_of_one_is_zero(self) -> None:
        self.assertEqual(exercise.approximate_natural_log(1.0), 0.0)

    def test_seven_terms_with_corrected_coefficients(self) -> None:
        # For x = 2, t = 1/2 and term k is (1/2)**k / k.
        expected = 1 / 2 + 1 / 8 + 1 / 24 + 1 / 64 + 1 / 160 + 1 / 384 + 1 / 896

        self.assertAlmostEqual(exercise.approximate_natural_log(2.0), expected)

    def test_convergence_boundary(self) -> None:
        # For x = 0.5, t = -1 and the terms alternate: -1 + 1/2 - 1/3 + ...
        self.assertAlmostEqual(exercise.approximate_natural_log(0.5), -319 / 420)

    def test_finite_sum_below_the_convergence_range(self) -> None:
        # For x = 0.25, t = -3.
        expected = -3 + 9 / 2 - 27 / 3 + 81 / 4 - 243 / 5 + 729 / 6 - 2187 / 7

        self.assertAlmostEqual(exercise.approximate_natural_log(0.25), expected)

    def test_accuracy_depends_on_the_input(self) -> None:
        near = abs(exercise.approximate_natural_log(1.1) - math.log(1.1))
        far = abs(exercise.approximate_natural_log(10.0) - math.log(10.0))

        self.assertLess(near, 1e-8)
        self.assertGreater(far, 0.3)

    def test_non_positive_and_non_finite_inputs_are_rejected(self) -> None:
        for x in (0.0, -0.5, -1.0, math.inf, -math.inf, math.nan):
            with self.subTest(x=x), self.assertRaises(ValueError):
                exercise.approximate_natural_log(x)

    def test_no_library_logarithm_is_called(self) -> None:
        source = inspect.getsource(exercise.approximate_natural_log)
        called = {
            getattr(node.func, "attr", getattr(node.func, "id", None))
            for node in ast.walk(ast.parse(source))
            if isinstance(node, ast.Call)
        }

        self.assertEqual(called & {"log", "log1p", "log2", "log10"}, set())

    def test_main_prints_the_approximation(self) -> None:
        with (
            patch("builtins.input", return_value="2"),
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        self.assertEqual(
            output.getvalue(), "Seven-term approximation of ln(x): 0.692262\n"
        )

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
