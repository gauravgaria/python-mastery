"""P09: Decimal to binary conversion (reference solution).

Algorithm:
    Divide by 2 repeatedly. Each remainder is the next binary digit, starting
    with the least significant one, so the digits are reversed at the end. Zero
    never enters the loop and is handled separately.

Examples:
    decimal_to_binary(0)  -> "0"
    decimal_to_binary(10) -> "1010"
    decimal_to_binary(25) -> "11001"

Complexity:
    The loop runs once per bit, about log2(number) times. Treating each division
    as constant time gives O(log n) time. For very large integers a division
    costs time proportional to the size of the number, so the total becomes
    quadratic in the number of bits. The digits need O(log n) space.

Python notes:
    number % 2 is the remainder and number // 2 the floor quotient. bin() does
    the conversion directly but adds a "0b" prefix.
"""


def decimal_to_binary(number: int) -> str:
    """Return the binary representation of a non-negative integer."""
    if number < 0:
        raise ValueError("number must be zero or greater")
    if number == 0:
        return "0"

    remainders: list[str] = []
    while number > 0:
        remainders.append(str(number % 2))
        number //= 2

    # The first remainder found is the rightmost digit.
    return "".join(reversed(remainders))


def decimal_to_binary_builtin(number: int) -> str:
    """Built-in alternative: remove the prefix from bin()."""
    if number < 0:
        raise ValueError("number must be zero or greater")

    return bin(number).removeprefix("0b")


def main() -> None:
    """Read a decimal number and print its binary form."""
    number = int(input("Enter a non-negative integer: "))
    print(f"Binary: {decimal_to_binary(number)}")


if __name__ == "__main__":
    main()
