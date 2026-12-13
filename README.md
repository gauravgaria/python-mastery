# Python Mastery

A structured Python learning and problem-solving repository: attempt each exercise
yourself, check your work with tests, then compare it with a complete reference
solution.

> **Status:** the repository foundation is in place. No task sheets or exercise
> solutions have been published yet. See the [learning index](docs/learning-index.md).

## Who it is for

- Learners building Python fundamentals through independent practice.
- Programmers revising Python behavior, data structures and algorithms.
- Anyone preparing for Python programming interviews.

## Learning domains

| Domain | Covers |
| --- | --- |
| [Python fundamentals](python_fundamentals/README.md) | Control flow, functions, strings, collections, object-oriented programming |
| [Data structures and algorithms](dsa/README.md) | Core structures, techniques and complexity analysis |
| [Advanced Python](advanced_python/README.md) | Language behavior, runtime internals, advanced features |

## Learning workflow

1. Read the problem in a sheet's `tasks/` module.
2. Implement the function marked `TODO`.
3. Run the practice check against your implementation.
4. Compare with the matching module in `solutions/`.
5. Revise with the sheet's `NOTES.md` and `INTERVIEW.md`.

## Repository structure

```text
python-mastery/
├── python_fundamentals/    Task sheets, added one at a time
├── dsa/                    Data structures and algorithms
├── advanced_python/        Advanced language topics
├── docs/                   Standards and guides
├── scripts/                Standard-library verification tooling
├── .github/                CI workflow and pull request template
└── .vscode/                Editor settings and recommended extensions
```

## Practice and solutions are separate

Each sheet keeps the two apart, with matching filenames and function signatures:

```text
python_fundamentals/sheet_NN_topic/
├── tasks/          Problem statement, signature and TODO
├── solutions/      Complete implementation and explanation
├── tests/          unittest tests for the shared contract
├── README.md
├── NOTES.md
└── INTERVIEW.md
```

## Requirements

- Python 3.12
- Git and Bash (on Windows, use Git Bash or WSL for `scripts/check.sh`)

There is nothing to install with `pip` and no virtual environment is required.
Everything uses the Python standard library.

## Getting started

```bash
git clone https://github.com/gauravgaria/python-mastery.git
cd python-mastery
bash scripts/check.sh
```

## Working with exercises

The commands below apply once a sheet is published. Replace the `NN`, `topic` and
problem placeholders with real names, and run them from the repository root.

Run a task or a solution:

```bash
python3 python_fundamentals/sheet_NN_topic/tasks/pNN_problem_name.py
python3 python_fundamentals/sheet_NN_topic/solutions/pNN_problem_name.py
```

An unsolved task raises `NotImplementedError` until you implement it.

Check your own task implementation:

```bash
python3 -m scripts.practice python_fundamentals.sheet_NN_topic pNN_problem_name
```

To refer to a solution, open the file with the same name under `solutions/`.

## Automated tests

```bash
python3 -m unittest discover -v   # tests only
bash scripts/check.sh             # full repository checks
```

Tests verify reference solutions by default. See the
[testing guide](docs/testing-guide.md).

## Debugging in VS Code

Open the folder, select a Python 3.12 interpreter, click beside a line number to set
a breakpoint, then choose **Python Debugger: Debug Python File**. Step over with
`F10` and into a function with `F11`. Full steps are in
[local development](docs/local-development.md).

## Learning progress

Published sheets and their status are tracked in the
[learning index](docs/learning-index.md).

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). The
[coding standards](docs/coding-standards.md) and
[exercise standard](docs/exercise-standard.md) define what a change must meet.

## Source attribution

Task sheets will be based on course exercises supplied to the repository owner, with
problem summaries written independently and the source credited in each sheet. This
is a personal learning repository. It is not an official CampusX repository and is
not affiliated with or endorsed by any course provider. See
[third-party notices](THIRD_PARTY_NOTICES.md).

## AI assistance

This repository is developed with AI coding assistants. Code, documentation and
reference solutions may be AI-generated or AI-assisted. Reference solutions must not
be read as the owner's or any learner's independent work.

## License

**Pending.** No license has been chosen yet, so no permission to copy, modify or
redistribute the content is currently granted beyond what GitHub's terms of service
and applicable law allow.
