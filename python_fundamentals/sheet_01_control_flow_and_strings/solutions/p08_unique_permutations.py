"""P08: Unique permutations of 1, 2, 3 and 4 (reference solution).

Algorithm:
    Four nested loops try every value in every position, 4**4 = 256 candidates.
    A candidate is kept when its values are all distinct, which a set reveals:
    duplicates collapse and make the set smaller. Because every loop visits the
    values in increasing order, the results are in lexicographical order.

Examples:
    generate_permutations()[0]  -> (1, 2, 3, 4)
    generate_permutations()[-1] -> (4, 3, 2, 1)
    len(generate_permutations()) -> 24, which is 4!

Complexity:
    The input is fixed, so the work is bounded: O(1). This method does not
    generalize well. For n values it would need n loops and test n**n
    candidates, while there are only n! permutations.

Python notes:
    Order matters in a permutation and not in a combination: there are 24
    permutations of these four values but only one combination of all four.
    itertools.permutations() handles any length and yields results in
    lexicographical order when its input is sorted.
"""

from itertools import permutations

VALUES = (1, 2, 3, 4)


def generate_permutations() -> list[tuple[int, int, int, int]]:
    """Return every permutation of 1, 2, 3 and 4 in lexicographical order."""
    results: list[tuple[int, int, int, int]] = []
    for first in VALUES:
        for second in VALUES:
            for third in VALUES:
                for fourth in VALUES:
                    candidate = (first, second, third, fourth)
                    # A repeated value would make the set smaller.
                    if len(set(candidate)) == len(candidate):
                        results.append(candidate)
    return results


def generate_permutations_with_itertools() -> list[tuple[int, int, int, int]]:
    """Standard-library alternative using itertools.permutations()."""
    return list(permutations(VALUES))


def main() -> None:
    """Print one permutation per line."""
    for permutation in generate_permutations():
        print(*permutation)


if __name__ == "__main__":
    main()
