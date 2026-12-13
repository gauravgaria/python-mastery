"""Tests for P10: greatest common divisor and least common multiple."""

import ast
import importlib
import inspect
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p10_gcd_and_lcm",
)

CASES = {
    (12, 18): (6, 36),
    (18, 12): (6, 36),
    (8, 15): (1, 120),  # Coprime.
    (7, 7): (7, 7),
    (5, 20): (5, 20),
    (-12, 18): (6, 36),
    (12, -18): (6, 36),
    (-12, -18): (6, 36),
    (10**20, 10**18): (10**18, 10**20),
}
ZERO_CASES = {
    (0, 0): (0, 0),
    (0, 5): (5, 0),
    (5, 0): (5, 0),
    (0, -5): (5, 0),
}


class GcdAndLcmTests(unittest.TestCase):
    def test_known_pairs(self) -> None:
        for (a, b), expected in CASES.items():
            with self.subTest(a=a, b=b):
                self.assertEqual(exercise.calculate_gcd_and_lcm(a, b), expected)

    def test_zero_inputs(self) -> None:
        for (a, b), expected in ZERO_CASES.items():
            with self.subTest(a=a, b=b):
                self.assertEqual(exercise.calculate_gcd_and_lcm(a, b), expected)

    def test_product_relationship(self) -> None:
        for a in range(1, 31):
            for b in range(1, 31):
                with self.subTest(a=a, b=b):
                    gcd, lcm = exercise.calculate_gcd_and_lcm(a, b)

                    self.assertEqual(gcd * lcm, a * b)
                    self.assertEqual((a % gcd, b % gcd), (0, 0))
                    self.assertEqual((lcm % a, lcm % b), (0, 0))

    def test_math_module_is_not_used(self) -> None:
        source = inspect.getsource(exercise.calculate_gcd_and_lcm)
        names = {
            node.id
            for node in ast.walk(ast.parse(source))
            if isinstance(node, ast.Name)
        }

        self.assertNotIn("math", names)
        self.assertNotIn("from math import", inspect.getsource(exercise))

    @unittest.skipUnless(
        hasattr(exercise, "calculate_gcd_and_lcm_builtin"),
        "solution-only alternative",
    )
    def test_math_alternative(self) -> None:
        alternative = exercise.calculate_gcd_and_lcm_builtin

        for (a, b), expected in {**CASES, **ZERO_CASES}.items():
            with self.subTest(a=a, b=b):
                self.assertEqual(alternative(a, b), expected)

    def test_main_prints_gcd_then_lcm(self) -> None:
        with (
            patch("builtins.input", side_effect=["12", "18"]),
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        self.assertEqual(output.getvalue(), "GCD (HCF): 6\nLCM: 36\n")

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
