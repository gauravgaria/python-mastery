"""P10: Greatest common divisor and least common multiple.

Problem:
    For two integers, find the greatest common divisor (GCD, also called the
    highest common factor, HCF) and the least common multiple (LCM).

Input:
    Two integers a and b.

Output:
    A tuple (gcd, lcm), in that order. Both values are non-negative.

Constraints:
    - Negative inputs are treated as their absolute values.
    - GCD(0, 0) is 0.
    - The LCM is 0 when either input is 0.
    - Use Euclid's algorithm yourself; do not use math.gcd() or math.lcm().

Example:
    a = 12, b = 18 -> (6, 36)

Learning objectives:
    - Implement Euclid's algorithm.
    - Derive the LCM from the GCD.
    - Guard against division by zero.
"""


def calculate_gcd_and_lcm(a: int, b: int) -> tuple[int, int]:
    """Return the GCD and the LCM of two integers."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement calculate_gcd_and_lcm()")


def main() -> None:
    """Read two integers and print their GCD and LCM."""
    a = int(input("Enter the first integer: "))
    b = int(input("Enter the second integer: "))
    gcd, lcm = calculate_gcd_and_lcm(a, b)
    print(f"GCD (HCF): {gcd}")
    print(f"LCM: {lcm}")


if __name__ == "__main__":
    main()
