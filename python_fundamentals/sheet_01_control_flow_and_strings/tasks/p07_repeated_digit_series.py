"""P07: Repeated-digit series.

Problem:
    Produce the first n numbers of the series 2, 22, 222, 2222, ... together
    with their sum.

Input:
    An integer n.

Output:
    A tuple (terms, total): the list of terms in order, and their sum.

Constraints:
    - n >= 1. A smaller n raises ValueError.
    - Use integer arithmetic rather than building the terms from digit strings.

Example (n = 5):
    ([2, 22, 222, 2222, 22222], 24690)

    Printed by main() as:
        2+22+222+2222+22222
        Sum of above series is: 24690

Learning objectives:
    - Use decimal place value.
    - Carry a value from one loop iteration to the next.
    - Return two related results.
"""


def calculate_repeated_digit_series(n: int) -> tuple[list[int], int]:
    """Return the first n repeated-digit terms and their sum."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement calculate_repeated_digit_series()")


def main() -> None:
    """Read n and print the series and its sum."""
    n = int(input("Enter n: "))
    terms, total = calculate_repeated_digit_series(n)
    print("+".join(str(term) for term in terms))
    print(f"Sum of above series is: {total}")


if __name__ == "__main__":
    main()
