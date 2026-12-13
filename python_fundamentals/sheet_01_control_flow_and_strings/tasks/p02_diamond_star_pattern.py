"""P02: Increasing and decreasing star pattern.

Problem:
    Build a left-aligned star pattern whose rows grow from one star to n stars
    and then shrink back to one star. The widest row appears only once.

Input:
    An integer n, the number of stars in the widest row.

Output:
    A list of strings, one per row, from top to bottom.

Constraints:
    - n >= 0. For n == 0 return an empty list.
    - A negative n raises ValueError.
    - Stars in a row are separated by one space.
    - No leading or trailing spaces.

Example (n = 3):
    *
    * *
    * * *
    * *
    *

Learning objectives:
    - Combine an ascending and a descending loop.
    - Avoid repeating the row where the direction changes.
"""


def generate_star_pattern(n: int) -> list[str]:
    """Return the rows of the increasing and decreasing star pattern."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement generate_star_pattern()")


def main() -> None:
    """Read n and print the pattern."""
    n = int(input("Enter n: "))
    for row in generate_star_pattern(n):
        print(row)


if __name__ == "__main__":
    main()
