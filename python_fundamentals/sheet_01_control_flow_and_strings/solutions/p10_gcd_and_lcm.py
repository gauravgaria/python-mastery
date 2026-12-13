"""P10: Greatest common divisor and least common multiple (reference solution).

Algorithm:
    Euclid's algorithm rests on gcd(a, b) == gcd(b, a % b). Replace the pair
    until the second number is 0; the first number is then the GCD. For non-zero
    inputs, gcd * lcm == |a * b|, which gives the LCM. Dividing before
    multiplying keeps the intermediate number small.

    GCD and HCF (highest common factor) are two names for the same value.

Examples:
    calculate_gcd_and_lcm(12, 18) -> (6, 36)
    calculate_gcd_and_lcm(0, 5)   -> (5, 0)
    calculate_gcd_and_lcm(0, 0)   -> (0, 0)

Complexity:
    Euclid's algorithm takes O(log min(|a|, |b|)) division steps for non-zero
    inputs, and O(1) auxiliary space, counting each operation on a fixed-size
    integer as constant time. Operations on very large integers cost more.

Python notes:
    For a positive divisor, % in Python never returns a negative result. Taking
    absolute values first keeps the outputs non-negative. math.gcd() and
    math.lcm() follow the same conventions for zero and negative inputs.
"""

import math


def calculate_gcd_and_lcm(a: int, b: int) -> tuple[int, int]:
    """Return the GCD and the LCM of two integers."""
    first, second = abs(a), abs(b)
    divisor, remainder = first, second
    while remainder:
        divisor, remainder = remainder, divisor % remainder

    # Either input being 0 means an LCM of 0. This also avoids 0 // 0.
    if first == 0 or second == 0:
        return divisor, 0

    return divisor, first // divisor * second


def calculate_gcd_and_lcm_builtin(a: int, b: int) -> tuple[int, int]:
    """Standard-library alternative using math.gcd() and math.lcm()."""
    return math.gcd(a, b), math.lcm(a, b)


def main() -> None:
    """Read two integers and print their GCD and LCM."""
    a = int(input("Enter the first integer: "))
    b = int(input("Enter the second integer: "))
    gcd, lcm = calculate_gcd_and_lcm(a, b)
    print(f"GCD (HCF): {gcd}")
    print(f"LCM: {lcm}")


if __name__ == "__main__":
    main()
