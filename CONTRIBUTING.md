# Contributing

Contributions that keep the repository clear and useful to learners are welcome, for
example:

- reporting an incorrect implementation or an inaccurate statement about Python;
- suggesting a relevant edge case;
- improving documentation or an algorithm explanation;
- proposing an alternative approach that teaches something.

## Before you start

- Read the [coding standards](docs/coding-standards.md),
  [exercise standard](docs/exercise-standard.md) and
  [testing guide](docs/testing-guide.md).
- Use Python 3.12 and its standard library only, with `unittest` for tests.
- For a new sheet or topic, open an issue first. Task sheets follow source material
  that the maintainer supplies.
- The project license is [pending](README.md#attribution-ai-assistance-and-license). Ask about contribution terms
  in an issue before investing significant work.

## Workflow

1. Create a branch from `develop`: `feat/…`, `fix/…` or `chore/…`.
2. Make a focused change.
3. Run `bash scripts/check.sh`.
4. Commit using [Conventional Commits](https://www.conventionalcommits.org/),
   for example `fix: correct boundary case in diamond pattern`.
5. Open a pull request against `develop` and complete the template.

Do not merge your own pull request.

## Content rules

Only submit work you have the right to share. Do not copy course notebooks, images,
question text or explanations. Say so in the pull request if AI tools helped.
