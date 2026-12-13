# Exercise standard

## Sheet layout

```text
python_fundamentals/sheet_NN_descriptive_topic/
├── __init__.py
├── tasks/        __init__.py and pNN_*.py
├── solutions/    __init__.py and pNN_*.py
├── tests/        __init__.py and test_pNN_*.py
├── README.md
├── NOTES.md
└── INTERVIEW.md
```

Sheet numbers are this repository's own sequence and are never reused. They need not
match course session numbers. For example, `session_3_task.ipynb` is published as
`sheet_01_control_flow_and_strings`. Each sheet records its original session
identifier. Contents of later sheets are unknown until their sources are available.

## Task module

A file in `tasks/` contains:

1. An independently written problem summary.
2. The input contract.
3. The output contract.
4. Constraints.
5. Representative examples.
6. Learning objectives.
7. The function signature.
8. A clear `TODO`.
9. A runnable `main()`.
10. An `if __name__ == "__main__":` guard.

```python
def calculate_total(numbers: list[int]) -> int:
    """Return the total of the supplied numbers."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement calculate_total()")
```

`main()` provides the input and output handling so the learner can focus on the
logic. Match it to the exercise: a class or decorator exercise needs a short
demonstration, not interactive input. A task never contains the solution, imports it
or hints at the implementation.

## Solution module

A file in `solutions/` contains:

1. The same problem identifier.
2. The same primary signature.
3. A complete, correct implementation.
4. A concise algorithm explanation.
5. Representative examples.
6. Meaningful comments.
7. Time complexity, where applicable.
8. Auxiliary space complexity, where applicable.
9. Python-specific observations.
10. Alternatives, only when they teach something.
11. A runnable `main()`.
12. An `if __name__ == "__main__":` guard.

Keep the main algorithm free of `input()` and `print()` where practical. Importing a
module must not prompt or print. A solution never depends on a task module.

## Educational approach

- Every question in a published sheet gets a complete solution.
- Preserve the learning objective: iterate in a loop exercise, recurse in a recursion
  exercise, implement the requested sort, and respect forbidden built-ins.
- A built-in shortcut is never the only solution. Label extra versions as
  *educational*, *Pythonic*, *brute-force* or *optimized* and explain the trade-offs.

## Specification integrity

The supplied sheet is the primary source. Never silently change the objective,
constraints, expected output, algorithm restrictions, formatting or definitions.
When the source is ambiguous or wrong, record in the sheet README:

- the inconsistency, without reproducing unauthorized text;
- why it is a problem;
- the chosen interpretation;
- the source expectation and the corrected expectation, clearly separated.

Tests follow the documented contract. Never invent missing questions or present an
assumption as a stated requirement.

## DSA problems

For a DSA problem, include as applicable: problem understanding, contracts, intuition,
brute-force and optimized solutions, a dry run, time and auxiliary space complexity,
edge cases, a correctness argument and data structure alternatives. State whether a
bound is average, worst-case or amortized. Count returned output separately from
auxiliary space, and do not claim O(1) space if input-dependent structures are
allocated.

## Sheet documents

**README.md:** sheet identifier, source attribution, original session identifier,
learning objectives, problem index with links to tasks and solutions, test commands,
documented assumptions and learning references.

**NOTES.md:** concepts, language behavior, common mistakes, short examples, algorithm
and complexity observations and useful idioms. Keep it concise enough to revise from.

**INTERVIEW.md:** questions and answers grounded in the sheet, covering basics,
intermediate behavior, relevant internals, algorithmic reasoning, complexity,
mistakes and follow-ups. About 30 to 40 is reasonable for a substantial 20-problem
sheet, but quality matters more than count. Link to earlier answers instead of
repeating them.
