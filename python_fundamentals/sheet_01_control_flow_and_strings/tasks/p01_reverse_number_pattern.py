"""P01: Reverse number pattern.

Problem:
    Build a triangle of numbers that count down. The first row holds n numbers,
    each following row holds one number fewer, and the last row holds one.

Input:
    An integer n.

Output:
    A list of strings, one per row, from the longest row to the shortest.

Constraints:
    - n >= 0. For n == 0 return an empty list.
    - A negative n raises ValueError.
    - Numbers in a row are separated by one space, with no trailing space.
    - Practise with nested for loops.

Example (n = 5):
    5 4 3 2 1
    4 3 2 1
    3 2 1
    2 1
    1

Learning objectives:
    - Control range() with a start, an exclusive stop and a negative step.
    - Nest one loop inside another.
"""


def generate_reverse_pattern(n: int) -> list[str]:
    """Return the rows of the reverse number pattern of height n."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement generate_reverse_pattern()")


def main() -> None:
    """Read n and print the pattern."""
    n = int(input("Enter n: "))
    for row in generate_reverse_pattern(n):
        print(row)


if __name__ == "__main__":
    main()
