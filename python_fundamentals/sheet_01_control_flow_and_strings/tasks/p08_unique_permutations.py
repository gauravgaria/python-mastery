"""P08: Unique permutations of 1, 2, 3 and 4.

Problem:
    List every order in which the integers 1, 2, 3 and 4 can be arranged.

Input:
    None. The four values are fixed.

Output:
    A list of 4-tuples in lexicographical order, from (1, 2, 3, 4) to
    (4, 3, 2, 1).

Constraints:
    - Each tuple contains each of the four values exactly once.
    - No tuple appears twice.
    - Practise with nested loops and checks for distinct values.

Example (start of the output):
    (1, 2, 3, 4), (1, 2, 4, 3), (1, 3, 2, 4), (1, 3, 4, 2), ...

Learning objectives:
    - Tell permutations (order matters) from combinations (it does not).
    - Count results before writing code that produces them.
"""


def generate_permutations() -> list[tuple[int, int, int, int]]:
    """Return every permutation of 1, 2, 3 and 4 in lexicographical order."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement generate_permutations()")


def main() -> None:
    """Print one permutation per line."""
    for permutation in generate_permutations():
        print(*permutation)


if __name__ == "__main__":
    main()
