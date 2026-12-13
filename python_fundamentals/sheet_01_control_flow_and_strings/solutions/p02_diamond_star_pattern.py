"""P02: Increasing and decreasing star pattern (reference solution).

Algorithm:
    First list the width of every row: 1 up to n, then n - 1 down to 1. A nested
    loop then builds a row of that many stars. Starting the second part at n - 1
    keeps the widest row from appearing twice, so a positive n gives
    n + (n - 1) = 2*n - 1 rows.

Examples:
    generate_star_pattern(2) -> ["*", "* *", "*"]
    generate_star_pattern(0) -> []

Complexity:
    The rows hold n**2 stars in total, so time and output space are O(n**2).
    Apart from the output, the list of widths and the current row need O(n).

Python notes:
    [*range(a), *range(b)] unpacks two ranges into one list. For n == 0 both
    ranges are empty, so no special case is needed.
"""


def generate_star_pattern(n: int) -> list[str]:
    """Return the rows of the increasing and decreasing star pattern."""
    if n < 0:
        raise ValueError("n must be zero or greater")

    # The descending part starts below n so that the peak is not repeated.
    widths = [*range(1, n + 1), *range(n - 1, 0, -1)]

    rows: list[str] = []
    for width in widths:
        stars: list[str] = []
        for _ in range(width):
            stars.append("*")
        rows.append(" ".join(stars))
    return rows


def main() -> None:
    """Read n and print the pattern."""
    n = int(input("Enter n: "))
    for row in generate_star_pattern(n):
        print(row)


if __name__ == "__main__":
    main()
