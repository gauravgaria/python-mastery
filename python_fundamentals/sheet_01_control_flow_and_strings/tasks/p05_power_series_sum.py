"""P05: Power series summation.

Problem:
    Add the first n terms of this series:

        1 + x**2 / 2 + x**3 / 3 + ... + x**n / n

    The first term is the number 1 itself, not x.

Input:
    A finite number x and an integer n.

Output:
    The sum as a float.

Constraints:
    - n >= 1. A smaller n raises ValueError. For n == 1 the sum is 1.0.
    - x and the result are within the practical range of a float.
    - Practise with a loop.

Example (x = 2, n = 3):
    1 + 4/2 + 8/3, approximately 5.666666666666667

Learning objectives:
    - Keep a running total.
    - Use the exponentiation operator and floating-point division.
"""


def calculate_series_sum(x: float, n: int) -> float:
    """Return the sum of the first n terms of the series for x."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement calculate_series_sum()")


def main() -> None:
    """Read x and n and print the sum of the series."""
    x = float(input("Enter x: "))
    n = int(input("Enter n: "))
    print(f"Sum of the series: {calculate_series_sum(x, n):.6f}")


if __name__ == "__main__":
    main()
