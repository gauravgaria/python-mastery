"""Run one problem's tests against the learner's task module.

Usage, from the repository root:

    python3 -m scripts.practice <sheet_package> <problem_module>
"""

import argparse
import os
import sys
import unittest

from scripts.exercise_loader import PRACTICE_VARIABLE


def run_practice(sheet: str, problem: str) -> int:
    """Return 0 if the learner's task passes, 1 if not, 2 if nothing was checked."""
    os.environ[PRACTICE_VARIABLE] = "1"
    suite = unittest.defaultTestLoader.loadTestsFromName(
        f"{sheet}.tests.test_{problem}"
    )
    result = unittest.TextTestRunner(verbosity=2).run(suite)

    if not result.wasSuccessful():
        return 1
    # A test that bypasses load_exercise() must not count as a practice pass.
    loaded_task = f"{sheet}.tasks.{problem}" in sys.modules
    loaded_solution = f"{sheet}.solutions.{problem}" in sys.modules
    if result.testsRun == 0 or not loaded_task or loaded_solution:
        print("No result: these tests did not verify your task.", file=sys.stderr)
        return 2
    return 0


def main(arguments: list[str] | None = None) -> int:
    """Parse the command line and run the selected practice tests."""
    parser = argparse.ArgumentParser(description="Check your own task solution.")
    parser.add_argument("sheet", help="for example python_fundamentals.sheet_NN_topic")
    parser.add_argument("problem", help="for example pNN_problem_name")
    options = parser.parse_args(arguments)
    return run_practice(options.sheet, options.problem)


if __name__ == "__main__":
    sys.exit(main())
