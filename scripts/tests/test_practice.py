"""Tests for running exercise tests against tasks or solutions."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from scripts import exercise_loader

SCRIPTS = Path(__file__).resolve().parent.parent
SHEET = "sample_sheet"
TEST_MODULE = """import unittest

from scripts.exercise_loader import load_exercise

exercise = load_exercise("sample_sheet", "p01_answer")


class AnswerTests(unittest.TestCase):
    def test_returns_the_answer(self) -> None:
        self.assertEqual(exercise.answer(), 42)
"""
CORRECT = "def answer() -> int:\n    return 42\n"
UNSOLVED = "def answer() -> int:\n    raise NotImplementedError\n"


class LoadExerciseTests(unittest.TestCase):
    def test_selects_package_from_practice_variable(self) -> None:
        cases = {"": "solutions", "0": "solutions", "1": "tasks"}
        for value, package in cases.items():
            with (
                self.subTest(value=value),
                mock.patch.dict(os.environ, {"PYM_PRACTICE": value}),
                mock.patch("importlib.import_module") as import_module,
            ):
                exercise_loader.load_exercise(SHEET, "p01_answer")

                import_module.assert_called_once_with(f"{SHEET}.{package}.p01_answer")


class PracticeCommandTests(unittest.TestCase):
    """Run the real command in a disposable copy of the tooling."""

    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        shutil.copytree(
            SCRIPTS,
            self.root / "scripts",
            ignore=shutil.ignore_patterns("tests", "__pycache__"),
        )
        for package in ("", "tasks", "solutions", "tests"):
            self.write(f"{SHEET}/{package}/__init__.py", "")
        self.write(f"{SHEET}/solutions/p01_answer.py", CORRECT)
        self.write(f"{SHEET}/tests/test_p01_answer.py", TEST_MODULE)

    def write(self, name: str, content: str) -> None:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def practise(self) -> int:
        completed = subprocess.run(
            [sys.executable, "-B", "-m", "scripts.practice", SHEET, "p01_answer"],
            cwd=self.root,
            capture_output=True,
            check=False,
            timeout=60,
        )
        return completed.returncode

    def test_correct_task_passes(self) -> None:
        self.write(f"{SHEET}/tasks/p01_answer.py", CORRECT)

        self.assertEqual(self.practise(), 0)

    def test_unsolved_task_fails_despite_a_correct_solution(self) -> None:
        self.write(f"{SHEET}/tasks/p01_answer.py", UNSOLVED)

        self.assertEqual(self.practise(), 1)

    def test_missing_task_never_falls_back_to_the_solution(self) -> None:
        self.assertEqual(self.practise(), 1)

    def test_test_that_bypasses_the_loader_is_not_a_pass(self) -> None:
        self.write(f"{SHEET}/tasks/p01_answer.py", CORRECT)
        bypass = TEST_MODULE.replace(
            'load_exercise("sample_sheet", "p01_answer")',
            '__import__("sample_sheet.solutions.p01_answer", fromlist=["answer"])',
        )
        self.write(f"{SHEET}/tests/test_p01_answer.py", bypass)

        self.assertEqual(self.practise(), 2)


if __name__ == "__main__":
    unittest.main()
