"""Tests for P08: unique permutations of 1, 2, 3 and 4."""

import importlib
import itertools
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from scripts.exercise_loader import load_exercise

exercise = load_exercise(
    "python_fundamentals.sheet_01_control_flow_and_strings",
    "p08_unique_permutations",
)


class PermutationTests(unittest.TestCase):
    def test_count_and_uniqueness(self) -> None:
        results = exercise.generate_permutations()

        self.assertEqual(len(results), 24)
        self.assertEqual(len(set(results)), 24)

    def test_each_result_uses_every_value_once(self) -> None:
        for result in exercise.generate_permutations():
            with self.subTest(result=result):
                self.assertIsInstance(result, tuple)
                self.assertEqual(sorted(result), [1, 2, 3, 4])

    def test_complete_and_lexicographically_ordered(self) -> None:
        self.assertEqual(
            exercise.generate_permutations(),
            sorted(itertools.permutations([1, 2, 3, 4])),
        )

    def test_source_example_rows(self) -> None:
        rows = [
            "".join(str(value) for value in result)
            for result in exercise.generate_permutations()
        ]

        self.assertEqual(
            rows[:11],
            [
                "1234",
                "1243",
                "1324",
                "1342",
                "1423",
                "1432",
                "2134",
                "2143",
                "2314",
                "2341",
                "2413",
            ],
        )

    @unittest.skipUnless(
        hasattr(exercise, "generate_permutations_with_itertools"),
        "solution-only alternative",
    )
    def test_itertools_alternative(self) -> None:
        results = exercise.generate_permutations_with_itertools()

        self.assertEqual(results, sorted(itertools.permutations([1, 2, 3, 4])))

    def test_main_prints_one_permutation_per_line(self) -> None:
        with (
            patch("builtins.input") as prompt,
            redirect_stdout(StringIO()) as output,
        ):
            exercise.main()

        lines = output.getvalue().splitlines()
        prompt.assert_not_called()
        self.assertEqual(len(lines), 24)
        self.assertEqual((lines[0], lines[-1]), ("1 2 3 4", "4 3 2 1"))

    def test_import_performs_no_console_io(self) -> None:
        with patch("builtins.input") as prompt, redirect_stdout(StringIO()) as output:
            importlib.reload(exercise)

        prompt.assert_not_called()
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
