"""P03: Centered star pyramid (reference solution).

Algorithm:
    Row i (counting from 1) has two parts: 2*(n - i) padding spaces, then
    2*i - 1 stars separated by spaces. Each step down adds two stars, which
    widens the row by four characters, two on each side. The padding therefore
    shrinks by two.

Examples:
    generate_star_pyramid(2) -> ["  *", "* * *"]
    generate_star_pyramid(0) -> []

Complexity:
    Row i has 2*n + 2*i - 3 characters, so all rows together have O(n**2)
    characters. Time and output space are O(n**2). Apart from the output, the
    lists for the current row need O(n).

Python notes:
    "*" * 3 repeats a string. The alternative below uses repetition instead of
    the inner loops and produces the same rows.
"""


def generate_star_pyramid(n: int) -> list[str]:
    """Return the rows of a centered star pyramid of height n."""
    if n < 0:
        raise ValueError("n must be zero or greater")

    rows: list[str] = []
    for row in range(1, n + 1):
        padding: list[str] = []
        for _ in range(2 * (n - row)):
            padding.append(" ")

        stars: list[str] = []
        for _ in range(2 * row - 1):
            stars.append("*")

        # Spaces go only between stars, so no row ends with a space.
        rows.append("".join(padding) + " ".join(stars))
    return rows


def generate_star_pyramid_with_repetition(n: int) -> list[str]:
    """Pythonic alternative: build each row with string repetition."""
    if n < 0:
        raise ValueError("n must be zero or greater")

    return [
        " " * (2 * (n - row)) + " ".join("*" * (2 * row - 1))
        for row in range(1, n + 1)
    ]


def main() -> None:
    """Read n and print the pyramid."""
    n = int(input("Enter n: "))
    for row in generate_star_pyramid(n):
        print(row)


if __name__ == "__main__":
    main()
