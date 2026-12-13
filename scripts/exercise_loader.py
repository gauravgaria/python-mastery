"""Select the implementation that an exercise test module verifies."""

import importlib
import os
from types import ModuleType

PRACTICE_VARIABLE = "PYM_PRACTICE"


def load_exercise(sheet: str, problem: str) -> ModuleType:
    """Import the reference solution, or the learner's task during practice.

    Args:
        sheet: Dotted package name of the task sheet.
        problem: Module name of the problem, without ``.py``.
    """
    practising = os.environ.get(PRACTICE_VARIABLE) == "1"
    package = "tasks" if practising else "solutions"
    # There is deliberately no fallback: a missing task must fail loudly.
    return importlib.import_module(f"{sheet}.{package}.{problem}")
