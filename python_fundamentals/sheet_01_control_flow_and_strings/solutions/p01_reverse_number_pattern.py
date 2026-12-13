"""P01: Reverse number pattern (reference solution).

Algorithm:
    The outer loop chooses where each row starts: n, then n - 1, down to 1. The
    inner loop counts from that start down to 1. The numbers of a row are
    collected in a list and joined, which avoids a trailing space.

Examples:
    generate_reverse_pattern(3) -> ["3 2 1", "2 1", "1"]
    generate_reverse_pattern(0) -> []

Complexity:
    n*(n+1)/2 numbers are produced, so time is O(n**2), treating the formatting
    of one number as constant. The returned rows use O(n**2) space. Apart from
    them, only the list for the current row is needed: O(n).

Python notes:
    range(start, stop, step) never includes stop, so counting down to 1 needs a
    stop of 0. str.join() puts the separator only between items.
"""


def generate_reverse_pattern(n: int) -> list[str]:
    """Return the rows of the reverse number pattern of height n."""
    if n < 0:
        raise ValueError("n must be zero or greater")

    rows: list[str] = []
    for start in range(n, 0, -1):
        values: list[str] = []
        for value in range(start, 0, -1):
            values.append(str(value))
        rows.append(" ".join(values))
    return rows


def main() -> None:
    """Read n and print the pattern."""
    n = int(input("Enter n: "))
    for row in generate_reverse_pattern(n):
        print(row)


if __name__ == "__main__":
    main()
