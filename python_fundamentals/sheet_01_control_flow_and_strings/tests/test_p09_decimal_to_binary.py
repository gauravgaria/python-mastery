"""Tests for P09: decimal to binary conversion."""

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
    "p09_decimal_to_binary",
)

CASES = {
    0: "0",
    1: "1",
    2: "10",
    7: "111",
    8: "1000",
    10: "1010",
    25: "11001",
    255: "11111111",
    256: "100000000",
}


class DecimalToBinaryTests(unittest.TestCase):
    def test_known_conversions(self) -> None:
        for number, expected in CASES.items():
            with self.subTest(number=number):
                self.assertEqual(exercise.decimal_to_binary(number), expected)

    def test_round_trip_through_int(self) -> None:
        for number in (*range(300), 10**30):
            with self.subTest(number=number):
                digits = exercise.decimal_to_binary(number)

                self.assertEqual(int(digits, 2), number)
                self.assertEqual(digits, digits.lstrip("0") or "0")

    def test_negative_numbers_are_rejected(self) -> None:
        for number in (-1, -10):
            with self.subTest(number=number), self.assertRaises(ValueError):
                exercise.decimal_to_binary(number)

    def test_no_built_in_conversion_is_used(self) -> None:
        source = inspect.getsource(exercise.decimal_to_binary)
        nodes = list(ast.walk(ast.parse(source)))
        called = {
            getattr(node.func, "attr", getattr(node.func, "id", None))
            for node in nodes
            if isinstance(node, ast.Call)
        }
        format_specs = [
            node.format_spec
            for node in nodes
            if isinstance(node, ast.FormattedValue) and node.format_spec
        ]

        self.assertEqual(called & {"bin", "format"}, set())
        self.assertEqual(format_specs, [])

    @unittest.skipUnless(
        hasattr(exercise, "decimal_to_binary_builtin"),
        "solution-only alternative",
    )
    def test_built_in_alternative(self) -> None:
        alternative = exercise.decimal_to_binary_builtin

        for number, expected in CASES.items():
            with self.subTest(number=number):
                self.assertEqual(alternative(number), expected)
        with self.assertRaises(ValueError):
            alternative(-1)

    def test_main_prints_the_binary_form(self) -> None:
        with (
            patch("builtins.input", return_value="10"),
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        self.assertEqual(output.getvalue(), "Binary: 1010\n")

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
