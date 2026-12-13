"""P05: Power series summation (reference solution).

Algorithm:
    Start the accumulator at the first term, which is the number 1. Then add
    x**k / k for every k from 2 to n.

Examples:
    calculate_series_sum(2.0, 3) -> about 5.666666666666667
    calculate_series_sum(9.0, 1) -> 1.0

Complexity:
    The loop runs n - 1 times. With float arithmetic each step is treated as
    constant time, giving O(n) time and O(1) auxiliary space. This does not hold
    for exact arbitrary-precision arithmetic, where numbers grow with k.

Python notes:
    ** is exponentiation (^ is bitwise XOR). / always performs floating-point
    division. The incremental alternative multiplies the previous power by x
    instead of computing each power again. Results can differ in the last
    digits because floats are rounded after every operation.
"""


def calculate_series_sum(x: float, n: int) -> float:
    """Return the sum of the first n terms of the series for x."""
    if n < 1:
        raise ValueError("n must be at least 1")

    total = 1.0  # The first term is literally 1, not x.
    for k in range(2, n + 1):
        total += x**k / k
    return total


def calculate_series_sum_incremental(x: float, n: int) -> float:
    """Alternative: keep the current power instead of recomputing it."""
    if n < 1:
        raise ValueError("n must be at least 1")

    total = 1.0
    power = x
    for k in range(2, n + 1):
        power *= x  # power is now x**k.
        total += power / k
    return total


def main() -> None:
    """Read x and n and print the sum of the series."""
    x = float(input("Enter x: "))
    n = int(input("Enter n: "))
    print(f"Sum of the series: {calculate_series_sum(x, n):.6f}")


if __name__ == "__main__":
    main()
