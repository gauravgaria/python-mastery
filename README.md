# Python Mastery

[![CI (develop)](https://github.com/gauravgaria/python-mastery/actions/workflows/ci.yml/badge.svg?branch=develop)](https://github.com/gauravgaria/python-mastery/actions/workflows/ci.yml?query=branch%3Adevelop)
![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Standard library only](https://img.shields.io/badge/dependencies-standard%20library%20only-2ea44f)
![Tests: unittest](https://img.shields.io/badge/tests-unittest-informational)
![Data structures and algorithms: planned](https://img.shields.io/badge/DSA-planned-lightgrey)

Python Mastery is a structured, hands-on Python programming and problem-solving
repository. It combines independent coding exercises, complete reference
implementations, automated tests, algorithmic analysis, Python-specific concepts and
technical interview preparation.

It is more than a folder of answers: each problem has a written contract, an unsolved
version to practise on, a documented solution and tests that judge both by the same
rules.

## Contents

- [At a glance](#at-a-glance)
- [Learning domains](#learning-domains)
- [Published task sheets](#published-task-sheets)
- [How to learn with this repository](#how-to-learn-with-this-repository)
- [Getting started](#getting-started)
- [Repository structure](#repository-structure)
- [Solution methodology](#solution-methodology)
- [Testing and continuous integration](#testing-and-continuous-integration)
- [Engineering standards](#engineering-standards)
- [Interview preparation](#interview-preparation)
- [About this learning journey](#about-this-learning-journey)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [Attribution, AI assistance and license](#attribution-ai-assistance-and-license)

## At a glance

| Measure | Count |
| --- | --- |
| Task sheets available | 1 |
| Practice exercises | 20 |
| Complete reference solutions | 20 |
| Exercise test modules | 20 |
| Automated test methods | 151 (127 exercise, 24 tooling) |
| Interview questions with answers | 38 |
| External Python dependencies | 0 |

Test counts are from a local run on Python 3.12. The badge above shows the current
CI result for the `develop` branch.

These numbers describe published material. Reference solutions are not a record of
exercises that anyone has completed independently.

## Learning domains

| Domain | Available now | Planned |
| --- | --- | --- |
| [Python fundamentals](python_fundamentals/README.md) | Control flow, loops, functions, mathematical programming, strings, collections | Further sheets, including object-oriented programming when its material arrives |
| [Data structures and algorithms](dsa/README.md) | Nothing yet | Arrays, strings, hashing, searching and sorting, linked lists, stacks and queues, trees and graphs, recursion, backtracking, dynamic programming |
| [Advanced Python](advanced_python/README.md) | Nothing yet | Object behavior, mutability, iterators and generators, decorators, closures, context managers, runtime internals, concurrency |

## Published task sheets

### Sheet 01: Control flow, mathematical programming and strings

[Overview](python_fundamentals/sheet_01_control_flow_and_strings/README.md) ·
[Revision notes](python_fundamentals/sheet_01_control_flow_and_strings/NOTES.md) ·
[Interview questions](python_fundamentals/sheet_01_control_flow_and_strings/INTERVIEW.md) ·
[Practice](python_fundamentals/sheet_01_control_flow_and_strings/tasks/) ·
[Solutions](python_fundamentals/sheet_01_control_flow_and_strings/solutions/) ·
[Tests](python_fundamentals/sheet_01_control_flow_and_strings/tests/)

20 exercises. You will practise loop construction and exact output, series and
numeric algorithms, string processing, and choosing lists, sets and dictionaries.

<details>
<summary>The 20 problems</summary>

| Group | Problems |
| --- | --- |
| Patterns | P01 reverse numbers · P02 increasing and decreasing stars · P03 centered pyramid · P04 number triangle |
| Mathematics | P05 power series · P06 natural logarithm · P07 repeated-digit series · P08 permutations · P09 decimal to binary · P10 GCD and LCM |
| Strings | P11 acronym · P12 insert at midpoint · P13 lower case first · P14 digit sum and average · P15 extract digits · P16 symmetrical string · P17 reverse words |
| Collections | P18 uncommon words · P19 word position · P20 remove duplicate characters |

The [sheet overview](python_fundamentals/sheet_01_control_flow_and_strings/README.md#problem-index)
links each problem to its task, solution and tests.

</details>

The [learning index](docs/learning-index.md) tracks what is published.

## How to learn with this repository

```mermaid
flowchart TD
    A[Read the problem] --> B[Implement the practice function]
    B --> C[Run and debug]
    C --> D[Check with the tests]
    D -->|a test fails| C
    D -->|tests pass| E[Compare the reference solution]
    E --> F[Study complexity and alternatives]
    F --> G[Revise notes and interview questions]
```

A task and its solution share a filename and a function signature, so the same tests
can verify either one. The tests check `solutions/` by default. The practice runner
checks your file under `tasks/` and never substitutes the reference solution.

## Getting started

Requirements: Python 3.12, Git and Bash. On Windows, use Git Bash or WSL for
`scripts/check.sh`, and `python` or `py -3.12` if `python3` is not available. There
is nothing to install with `pip`, and no virtual environment or framework.

```bash
python3 --version
git clone https://github.com/gauravgaria/python-mastery.git
cd python-mastery
code .   # optional: open in VS Code
```

Practise a problem: edit the task file, run it, then check it.

```bash
python3 python_fundamentals/sheet_01_control_flow_and_strings/tasks/p01_reverse_number_pattern.py
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p01_reverse_number_pattern
```

Both fail until you implement the function. Then run the reference solution:

```bash
python3 python_fundamentals/sheet_01_control_flow_and_strings/solutions/p01_reverse_number_pattern.py
```

Run all tests, or the complete repository gate:

```bash
python3 -m unittest discover -v
bash scripts/check.sh
```

VS Code setup and debugging steps are in
[local development](docs/local-development.md).

## Repository structure

```text
python-mastery/
├── python_fundamentals/
│   └── sheet_01_control_flow_and_strings/
│       ├── tasks/          Unsolved: problem statement, signature, TODO
│       ├── solutions/      Implementation, explanation, complexity
│       ├── tests/          unittest tests for the shared contract
│       ├── README.md       Problem index, corrections and assumptions
│       ├── NOTES.md        Revision notes
│       └── INTERVIEW.md    Interview questions and answers
├── dsa/                    Data structures and algorithms (no problems yet)
├── advanced_python/        Advanced language topics (no material yet)
├── docs/                   Standards, testing and setup guides
├── scripts/                Repository checks and practice runner
├── .github/                CI workflow and pull request template
└── .vscode/                Editor settings and recommended extensions
```

One problem is always three files with matching names:

```text
tasks/p01_reverse_number_pattern.py
solutions/p01_reverse_number_pattern.py
tests/test_p01_reverse_number_pattern.py
```

## Solution methodology

1. Understand the problem.
2. Define the input and output contract.
3. Build the intuition for an algorithm.
4. Write a readable educational implementation.
5. Add a Pythonic or optimized alternative when it teaches something.
6. Analyze time and auxiliary space.
7. Identify edge cases.
8. Verify with automated tests.
9. Revise the related concepts and interview questions.

<details>
<summary>Example: P20, remove duplicate characters (shows the solution)</summary>

**Contract:** keep the first occurrence of each character, in order:
`"programming"` → `"progamin"`.

**Intuition:** remember what has been seen. A set answers that quickly; a list keeps
the order.

```python
def remove_duplicate_characters(text: str) -> str:
    """Return text with only the first occurrence of each character."""
    seen: set[str] = set()
    kept: list[str] = []
    for character in text:
        if character not in seen:
            seen.add(character)
            kept.append(character)
    return "".join(kept)
```

**Complexity:** O(n) time on average; O(k) auxiliary space for `k` distinct
characters. **Pythonic alternative:** `"".join(dict.fromkeys(text))`.
**Edge cases:** empty input, case differences, spaces and punctuation.

</details>

## Testing and continuous integration

- Tests use the built-in `unittest`, with one test module per problem.
- They cover source examples, boundaries, invalid input where the contract defines
  it, exact console output and forbidden shortcuts.
- `bash scripts/check.sh` also checks syntax, repository structure, task and solution
  signatures, Markdown links and import independence.
- [GitHub Actions](.github/workflows/ci.yml) runs that script on Python 3.12 for
  pushes and pull requests to `develop` and `main`.

See the [testing guide](docs/testing-guide.md).

## Engineering standards

| Practice | Why |
| --- | --- |
| PEP 8-inspired style, four spaces, 88 columns, consistent names | Code reads the same everywhere |
| Type annotations, docstrings, meaningful comments | Contracts are visible without running code |
| Logic separated from console input and output | Functions can be tested and reused |
| Every module runs on its own, standard library only | Nothing to set up before learning |
| Deterministic tests with boundary and edge cases | A failure means something changed |
| Stated time and auxiliary space complexity | Trade-offs are explicit |
| Conventional Commits, focused pull requests, CI | History stays reviewable |

The style rules are reviewed by people except where the
[coding standards](docs/coding-standards.md) say a rule is checked. No external
linter or type checker runs. See also the
[exercise standard](docs/exercise-standard.md).

## Interview preparation

Each sheet has questions and answers on the concepts its problems use: language
behavior, algorithmic reasoning, choice of data structure, complexity, common
mistakes, and interpreter details where they matter. Answers separate Python
language guarantees from CPython behavior. It is revision material for these topics,
not exhaustive interview coverage.

Start with the
[Sheet 01 interview questions](python_fundamentals/sheet_01_control_flow_and_strings/INTERVIEW.md).

## About this learning journey

This repository documents the continued development of Python programming and
problem-solving knowledge by an experienced software developer. The emphasis is on
carrying software engineering practice into Python: understanding how the language
behaves, reasoning about algorithms, writing maintainable code, testing with
discipline and continuing to learn.

## Roadmap

The fundamentals collection is expected to contain ten task sheets.

| Sheet | Content |
| --- | --- |
| 01 | Available: control flow, mathematical programming and strings |
| 02–10 | Awaiting source material; topics not yet known |

Data structures and algorithms, and advanced Python, will grow separately. There are
no fixed dates.

## Contributing

Corrections and improvements are welcome: a wrong implementation, a missing edge
case, a clearer explanation, a useful alternative or an inaccurate statement about
Python. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Attribution, AI assistance and license

Sheet 01 is based on exercises from CampusX Python learning material. Problem
summaries, code, tests and notes are written for this repository; original notebooks,
images and course text are not published. This is an independently maintained
learning repository, not an official CampusX repository, and it is not affiliated
with or endorsed by CampusX. See [third-party notices](THIRD_PARTY_NOTICES.md).

This repository is developed with AI coding assistants. Code, documentation and
reference solutions may be AI-generated or AI-assisted, and must not be read as the
owner's or any learner's independent work.

**License: pending.** No license has been chosen, so no permission to copy, modify or
redistribute the content is currently granted beyond what GitHub's terms of service
and applicable law allow.
