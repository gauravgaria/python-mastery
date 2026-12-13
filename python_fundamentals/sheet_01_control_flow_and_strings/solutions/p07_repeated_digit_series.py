"""P07: Repeated-digit series (reference solution).

Algorithm:
    Each term is the previous one shifted one decimal place with a new 2 added:
    term = term * 10 + 2. Add every term to a running total.

Examples:
    calculate_repeated_digit_series(3) -> ([2, 22, 222], 246)
    calculate_repeated_digit_series(1) -> ([2], 2)

Complexity:
    Term k has k digits, and Python integers grow as needed, so work on term k
    costs O(k). The n terms therefore take O(n**2) time, and the returned list
    holds O(n**2) digits. Apart from the returned values, the working numbers
    need O(n).

Python notes:
    Java's int is 32 bits and would overflow at the tenth term. Python's int has
    arbitrary precision. CPython does limit conversion between int and decimal
    text (4300 digits by default), so printing a longer term, or building one
    with int("2" * k), raises ValueError unless the limit is raised.
"""


def calculate_repeated_digit_series(n: int) -> tuple[list[int], int]:
    """Return the first n repeated-digit terms and their sum."""
    if n < 1:
        raise ValueError("n must be at least 1")

    terms: list[int] = []
    term = 0
    total = 0
    for _ in range(n):
        term = term * 10 + 2  # Shift left one decimal place, then append a 2.
        terms.append(term)
        total += term
    return terms, total


def calculate_repeated_digit_series_by_repetition(n: int) -> tuple[list[int], int]:
    """Alternative: build each term from repeated text."""
    if n < 1:
        raise ValueError("n must be at least 1")

    terms = [int("2" * length) for length in range(1, n + 1)]
    return terms, sum(terms)


def main() -> None:
    """Read n and print the series and its sum."""
    n = int(input("Enter n: "))
    terms, total = calculate_repeated_digit_series(n)
    print("+".join(str(term) for term in terms))
    print(f"Sum of above series is: {total}")


if __name__ == "__main__":
    main()
