"""P06: Natural logarithm approximation.

Problem:
    Approximate the natural logarithm of x with the first seven terms of this
    series. With t = (x - 1) / x, add:

        t + t**2/2 + t**3/3 + t**4/4 + t**5/5 + t**6/6 + t**7/7

Input:
    One real number x.

Output:
    The seven-term sum as a float. It is an approximation, not the exact value.

Constraints:
    - x is positive and finite. Otherwise raise ValueError.
    - Use exactly seven terms.
    - Do not use math.log() or another library logarithm.

Example (x = 2):
    approximately 0.692262 (the true value of ln 2 is about 0.693147)

Learning objectives:
    - Evaluate a series whose terms follow a pattern.
    - Validate input before calculating.
    - Compare an approximation with the true value.
"""


def approximate_natural_log(x: float) -> float:
    """Return the seven-term approximation of the natural logarithm of x."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement approximate_natural_log()")


def main() -> None:
    """Read x and print the approximation."""
    x = float(input("Enter a positive number x: "))
    result = approximate_natural_log(x)
    print(f"Seven-term approximation of ln(x): {result:.6f}")


if __name__ == "__main__":
    main()
