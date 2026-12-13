"""P04: Descending number triangle (reference solution).

Algorithm:
    The outer loop counts up, so each row is longer than the one before. For row
    i the inner loop counts down from i to 1.

    P01 also counts down inside a row, but its outer loop counts down too, so
    its rows get shorter. Here the rows get longer.

Examples:
    generate_number_triangle(3) -> ["1", "2 1", "3 2 1"]
    generate_number_triangle(0) -> []

Complexity:
    n*(n+1)/2 numbers are produced, so time and output space are O(n**2),
    treating the formatting of one number as constant. Apart from the output,
    the current row needs O(n).

Python notes:
    The inner range depends on the outer variable. Its bounds are evaluated
    again each time the inner loop starts.
"""


def generate_number_triangle(n: int) -> list[str]:
    """Return the rows of the descending number triangle of height n."""
    if n < 0:
        raise ValueError("n must be zero or greater")

    rows: list[str] = []
    for length in range(1, n + 1):
        values: list[str] = []
        for value in range(length, 0, -1):
            values.append(str(value))
        rows.append(" ".join(values))
    return rows


def main() -> None:
    """Read n and print the triangle."""
    n = int(input("Enter n: "))
    for row in generate_number_triangle(n):
        print(row)


if __name__ == "__main__":
    main()
