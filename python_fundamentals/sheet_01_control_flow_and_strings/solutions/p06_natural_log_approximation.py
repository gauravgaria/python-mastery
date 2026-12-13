"""P06: Natural logarithm approximation (reference solution).

Algorithm:
    Compute t = (x - 1) / x once, then add t**k / k for k from 1 to 7.

    The full infinite series equals ln(x) when x >= 0.5. At x == 0.5 it converges
    only conditionally, and slowly. For 0 < x < 0.5 the seven terms can still be
    added, but the infinite series does not converge, so the result is not a
    meaningful logarithm.

    Seven terms are a truncation. The error is small when x is close to 1,
    where t is close to 0, and grows as t moves away from 0.

Examples:
    approximate_natural_log(1.0) -> 0.0
    approximate_natural_log(2.0) -> about 0.692262 (ln 2 is about 0.693147)

Complexity:
    The number of terms is fixed, so time and auxiliary space are O(1) with
    float arithmetic.

Python notes:
    math.isfinite() rejects infinity and NaN. NaN needs this explicit check
    because every ordering comparison with NaN is False. For x extremely close
    to 0 the powers exceed the float range and Python raises OverflowError.
"""

import math

TERM_COUNT = 7


def approximate_natural_log(x: float) -> float:
    """Return the seven-term approximation of the natural logarithm of x."""
    if not math.isfinite(x) or x <= 0:
        raise ValueError("x must be a positive finite number")

    t = (x - 1) / x
    total = 0.0
    for k in range(1, TERM_COUNT + 1):
        total += t**k / k
    return total


def main() -> None:
    """Read x and print the approximation."""
    x = float(input("Enter a positive number x: "))
    result = approximate_natural_log(x)
    print(f"Seven-term approximation of ln(x): {result:.6f}")


if __name__ == "__main__":
    main()
