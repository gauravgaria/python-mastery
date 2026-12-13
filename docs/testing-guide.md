# Testing guide

Tests use `unittest` from the standard library. Run all commands from the repository
root.

## Commands

| Command | Does |
| --- | --- |
| `bash scripts/check.sh` | All repository checks, the same as CI |
| `python3 -m unittest discover -v` | Every test |
| `python3 -m unittest discover -v -s python_fundamentals -t .` | One domain |

A domain command reports that no tests ran, and exits with a nonzero status, until
that domain has tests.

## What `check.sh` verifies

1. Python is 3.12 or newer. The supported version is 3.12, which CI uses.
2. Repository structure: required files, package markers, sheet and problem names,
   paired task and solution modules with matching signatures, `main()` and its guard,
   no imports between tasks, solutions and tests that would mix them up, and no
   private working files such as agent instructions or internal reports.
3. Syntax, the [checked conventions](coding-standards.md), relative Markdown links,
   and no committed bytecode, notebooks or checkpoints.
4. `unittest` discovery and execution. Any failure gives a nonzero exit status.

It reads source files and never rewrites them. Git-ignored files are not inspected.

A passing run shows that the reference solutions meet their tested contracts. It
says nothing about your own task implementations; use practice mode for those.

## Writing exercise tests

Import the module under test through the loader, never from `solutions` directly:

```python
from scripts.exercise_loader import load_exercise

exercise = load_exercise("python_fundamentals.sheet_NN_topic", "pNN_problem_name")
```

Name the file `tests/test_pNN_problem_name.py`. Cover what the contract calls for:

- representative, boundary, empty, single-element, duplicate and negative inputs;
- exact output format, and source-specific restrictions;
- floating-point results with `assertAlmostEqual` or `math.isclose`;
- invalid input only when the problem defines the behavior.

Use descriptive names, deterministic data and `subTest()` for tables of cases. Use
`unittest.mock`, `contextlib` and `io` when console behavior must be tested. Test
only the shared contract, and skip tests for solution-only alternatives when the
loaded module does not provide them.

## Practice mode

```bash
python3 -m scripts.practice python_fundamentals.sheet_NN_topic pNN_problem_name
```

This runs that problem's tests against your `tasks/` module.

| Exit status | Meaning |
| --- | --- |
| 0 | Your implementation passed |
| 1 | A test failed, or your module or function could not be used |
| 2 | Nothing verified your task, so there is no result |

It never falls back to the reference solution. Unsolved tasks do not affect the
default checks, because those always test `solutions/`.

## Local checks and CI

A local run shows that the checks pass on your machine. The GitHub Actions workflow
runs the same script on Python 3.12 for pull requests to, and pushes to, `develop`
and `main`. Only a finished workflow run on GitHub shows that CI passed.

## Needs human review

The script is not a linter or type checker. Review these by hand: PEP 8 style beyond
the checked rules, type annotation accuracy, unused imports and import cycles,
naming of functions and classes, docstring and explanation quality, algorithm and
complexity correctness, test adequacy, and copyright and attribution.
