# Coding standards

"Checked" rules are enforced by `bash scripts/check.sh`. Everything else is reviewed
by a person.

## Formatting

| Rule | Checked |
| --- | --- |
| UTF-8, LF line endings, final newline | Yes |
| No trailing whitespace | Yes |
| Four spaces per level, no tab indentation in Python | Tabs only |
| Python lines of at most 88 characters (a repository convention) | Yes |
| Two blank lines around top-level functions and classes | No |
| Blank lines between logical sections, consistent multiline layout | No |

## Naming

| Item | Convention | Checked |
| --- | --- | --- |
| Repository | `kebab-case` | No |
| Python directories and modules | `snake_case` | Modules only |
| Task sheets | `sheet_NN_descriptive_topic` | Yes |
| Problem files | `pNN_descriptive_problem_name.py` | Yes |
| DSA problem files | Stable number and descriptive name | No |
| Functions and variables | `snake_case` | No |
| Classes | `PascalCase` | No |
| Constants | `UPPER_CASE` | No |
| Test modules and methods | `test_descriptive_name.py`, `test_behavior` | No |
| Branches | `feat/…`, `fix/…`, `chore/…` | No |

A task and its solution use the same filename. Avoid names that say nothing, such as
`program1.py`, `temp.py`, `solution_new.py` or `final_final.py`. Prefer full words.

## Readability

- Prefer explicit control flow to clever one-liners.
- Avoid deep nesting, unnecessary classes, global state and premature optimization.
- Remove duplication when it improves clarity, not for its own sake.
- Build only what the problem needs.

## Type annotations

Annotate parameters, return values, relevant class attributes, complex collections
and optional values using Python 3.12 syntax such as `list[int]` and `str | None`.
Obvious local variables need no annotation. No static type checker runs here, so
annotation accuracy is a review responsibility.

## Imports

- Standard library first, then repository imports, in separate groups.
- Use absolute imports. No wildcard imports (checked), unused imports or cycles.
- Do not modify `sys.path` to make an import work.
- Task and solution modules import only the standard library, so that each file also
  runs directly with `python3 path/to/file.py`.

## Errors

- Raise specific exceptions and catch only what you can handle.
- Never use a bare `except` or silently discard a failure.
- Handle invalid input only where the problem contract defines the behavior.

## Comments and docstrings

Give each module and meaningful function a concise docstring. Use comments to explain
why an approach works, algorithmic decisions, Python-specific behavior and boundary
conditions. Do not restate the code. Write in professional English.
