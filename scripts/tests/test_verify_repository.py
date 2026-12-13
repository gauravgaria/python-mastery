"""Tests for the structural repository checks."""

import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts import verify_repository as verifier

SHEET = "python_fundamentals/sheet_01_example_topic"
MODULE = '''"""Example."""


def double(value: int) -> int:
    """Return twice the value."""
    return value * 2


def main() -> None:
    """Demonstrate the function."""


if __name__ == "__main__":
    main()
'''


def write(root: Path, name: str, content: str = "") -> None:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


class RepositoryTestCase(unittest.TestCase):
    """Provide a disposable repository that satisfies every check."""

    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True, timeout=60)

        for name in verifier.REQUIRED_FILES:
            write(self.root, name)
        for package in (*verifier.LEARNING_DOMAINS, "scripts"):
            write(self.root, f"{package}/__init__.py")
        for document in verifier.SHEET_DOCUMENTS:
            write(self.root, f"{SHEET}/{document}")
        for package in ("", *verifier.SHEET_PACKAGES):
            write(self.root, f"{SHEET}/{package}/__init__.py")
        for package in ("tasks", "solutions"):
            write(self.root, f"{SHEET}/{package}/p01_double_value.py", MODULE)

    def assert_reported(self, fragment: str) -> None:
        errors = verifier.verify(self.root)
        self.assertTrue(
            any(fragment in error for error in errors),
            f"{fragment!r} not found in {errors}",
        )


class VerifyRepositoryTests(RepositoryTestCase):
    def test_well_formed_repository_passes(self) -> None:
        self.assertEqual(verifier.verify(self.root), [])

    def test_missing_required_file_is_reported(self) -> None:
        (self.root / "CONTRIBUTING.md").unlink()

        self.assert_reported("CONTRIBUTING.md: required file is missing")

    def test_source_convention_violations_are_reported(self) -> None:
        cases = {
            "trailing whitespace": b"value = 1 \n",
            "tab indentation": b"if True:\n\tpass\n",
            "longer than 88": b"value = '" + b"x" * 90 + b"'\n",
            "missing final newline": b"value = 1",
            "use LF line endings": b"value = 1\r\n",
            "not valid UTF-8": b"\xff\n",
        }
        for message, content in cases.items():
            with self.subTest(message):
                (self.root / "scripts/sample.py").write_bytes(content)

                self.assert_reported(message)

    def test_syntax_error_is_reported(self) -> None:
        write(self.root, "scripts/broken.py", "def broken(:\n")

        self.assert_reported("syntax error")

    def test_wildcard_import_is_reported(self) -> None:
        write(self.root, "scripts/wild.py", "from os import *\n")

        self.assert_reported("wildcard import")

    def test_missing_package_marker_is_reported(self) -> None:
        write(self.root, "dsa/arrays/test_example.py")

        self.assert_reported("dsa/arrays/__init__.py: missing package marker")

    def test_unignored_bytecode_is_reported(self) -> None:
        write(self.root, "scripts/__pycache__/module.pyc")

        self.assert_reported("bytecode")

    def test_notebook_checkpoint_is_reported(self) -> None:
        write(self.root, ".ipynb_checkpoints/sheet-checkpoint.ipynb")

        self.assert_reported("notebooks and checkpoints")

    def test_private_files_are_reported(self) -> None:
        names = (
            "AGENTS.md",
            "CLAUDE.md",
            "docs/CLAUDE.local.md",
            "docs/delivery/report.md",
            "python-mastery-private/notes.md",
        )
        for name in names:
            with self.subTest(name=name):
                write(self.root, name)

                self.assert_reported(f"{name}: private file must not be committed")

    def test_ignored_local_instructions_are_accepted(self) -> None:
        write(self.root, ".gitignore", "AGENTS.md\nCLAUDE.md\n")
        write(self.root, "AGENTS.md", "Local only.\n")
        write(self.root, "CLAUDE.md", "Local only.\n")

        self.assertEqual(verifier.verify(self.root), [])

    def test_tracked_private_file_is_reported_despite_ignore_rule(self) -> None:
        write(self.root, "AGENTS.md")
        subprocess.run(
            ["git", "add", "AGENTS.md"], cwd=self.root, check=True, timeout=60
        )
        write(self.root, ".gitignore", "AGENTS.md\n")

        self.assert_reported("AGENTS.md: private file must not be committed")

    def test_broken_markdown_link_is_reported(self) -> None:
        write(self.root, "README.md", "[gone](docs/missing.md)\n")

        self.assert_reported("broken link: docs/missing.md")

    def test_external_links_and_code_samples_are_not_checked(self) -> None:
        content = "[site](https://example.org)\n\n```\n[no](missing.md)\n```\n"
        write(self.root, "README.md", content)

        self.assertEqual(verifier.verify(self.root), [])


class VerifySheetTests(RepositoryTestCase):
    def test_task_without_solution_is_reported(self) -> None:
        (self.root / SHEET / "solutions/p01_double_value.py").unlink()

        self.assert_reported("must exist in both tasks/ and solutions/")

    def test_different_signature_is_reported(self) -> None:
        changed = MODULE.replace("value: int", "value: float")
        write(self.root, f"{SHEET}/solutions/p01_double_value.py", changed)

        self.assert_reported("double contract differs")

    def test_extra_alternative_in_solution_is_allowed(self) -> None:
        extra = MODULE + "\n\ndef double_by_addition(value: int) -> int:\n    ..."
        write(self.root, f"{SHEET}/solutions/p01_double_value.py", extra + "\n")

        self.assertEqual(verifier.verify(self.root), [])

    def test_missing_main_guard_is_reported(self) -> None:
        unguarded = MODULE.partition("\n\nif __name__")[0]
        write(self.root, f"{SHEET}/tasks/p01_double_value.py", unguarded)

        self.assert_reported("needs main() and its guard")

    def test_test_importing_a_solution_is_reported(self) -> None:
        source = "from python_fundamentals.sheet_01_example_topic import solutions\n"
        write(self.root, f"{SHEET}/tests/test_p01_double_value.py", source)

        self.assert_reported("must not import from solutions/")

    def test_duplicate_sheet_number_is_reported(self) -> None:
        write(self.root, "python_fundamentals/sheet_01_another_topic/README.md")

        self.assert_reported("sheet number sheet_01 is used twice")


if __name__ == "__main__":
    unittest.main()
