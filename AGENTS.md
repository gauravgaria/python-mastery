# Repository working agreement

This is the authoritative agreement for coding agents and contributors.

## Purpose

A public repository for learning Python: unsolved practice tasks, complete reference
solutions, automated tests and revision notes. It is a learning repository, not an
application. Do not add enterprise architecture, services or governance to it.

## Platform and dependencies

- Python 3.12, standard library only.
- Tests use `unittest`.
- Do not add web, AI, data or machine learning frameworks (including FastAPI, Django,
  Flask, NumPy, Pandas, LangChain), databases, Docker, Kubernetes or cloud
  infrastructure.
- Do not add uv, Poetry, pip-installed dependencies, pytest, Ruff, Black, mypy,
  virtual environment requirements, packaging or build systems.
- Do not create `requirements.txt`, `pyproject.toml` or lockfiles.
- Do not install system packages or change global machine configuration.

## Layout and naming

- Top-level directories are learning domains: `python_fundamentals/`, `dsa/`,
  `advanced_python/`. No `src/` layout.
- Task sheets are `python_fundamentals/sheet_NN_descriptive_topic/`.
- DSA work belongs in `dsa/`, never inside a task sheet.
- Create a directory only when it receives real content. No placeholders.
- Every directory containing Python code needs `__init__.py`.
- Naming rules are in the [coding standards](docs/coding-standards.md).

## Required standards

- Code: [coding standards](docs/coding-standards.md). Four spaces, 88 columns,
  annotated function contracts, absolute imports, professional English.
- Exercises and sheet documents: [exercise standard](docs/exercise-standard.md).
  Every problem has a task module and a solution module with matching signatures.
- Tests: [testing guide](docs/testing-guide.md).

## Attribution and public content

- Never commit original course notebooks, instructor images, verbatim course text,
  private material, personal data, credentials or content from private repositories.
- Write problem summaries and explanations independently and credit the source.
- Follow [third-party notices](THIRD_PARTY_NOTICES.md).
- Disclose AI assistance. Never present generated solutions as learner work.
- Do not choose or change the license without the owner's approval.

## Scope and authorization

- Work only on the authorized assignment. Do not invent task sheets, questions,
  topics or requirements. Label assumptions as assumptions.
- Inspect repository identity, branch and working tree before changing anything.
- Preserve existing user changes. Never reset or discard them.
- Remote operations (push, pull request, merge, release, settings) each need the
  owner's authorization.
- If a required branch or input is missing, report it instead of inventing one.

## Git workflow

- Branch from `develop`: `feat/…`, `fix/…` or `chore/…`.
- Use Conventional Commits. Commits represent real work only.
- Pull requests target `develop`. Never push to `main`, self-approve or self-merge.
- One task sheet is normally one cohesive pull request.

## Verification

Run `bash scripts/check.sh` before handoff and report its actual output. Record
checks that did not run as `NOT_RUN`. Do not claim CI passed unless the workflow ran.
