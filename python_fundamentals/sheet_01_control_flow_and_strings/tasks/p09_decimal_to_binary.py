"""P09: Decimal to binary conversion.

Problem:
    Write a base-10 integer in base 2.

Input:
    An integer number.

Output:
    A string of binary digits, without a "0b" prefix or leading zeros.

Constraints:
    - number >= 0. A negative number raises ValueError.
    - Zero is written as "0".
    - Use repeated division by two. Do not use bin(), format() or a format
      specification in your main solution.

Examples:
    0  -> "0"
    10 -> "1010"
    25 -> "11001"

Learning objectives:
    - Use floor division and the remainder operator together.
    - Notice the order in which the digits are discovered.
"""


def decimal_to_binary(number: int) -> str:
    """Return the binary representation of a non-negative integer."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement decimal_to_binary()")


def main() -> None:
    """Read a decimal number and print its binary form."""
    number = int(input("Enter a non-negative integer: "))
    print(f"Binary: {decimal_to_binary(number)}")


if __name__ == "__main__":
    main()
