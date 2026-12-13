"""P14: Sum and average of the digits in a string (reference solution).

Algorithm:
    Check each character against the ten ASCII digits. For each digit, add its
    value to the sum and increase the count. Divide only if the count is not 0.

Examples:
    calculate_digit_statistics("hel123O4every093") -> (22, 3.142857142857143)
    calculate_digit_statistics("abc") -> (0, None)

    The first example has seven digits, 1 2 3 4 0 9 3, so the average is 22/7.

Complexity:
    O(n) time and O(1) auxiliary space, treating the sum and count as
    fixed-size integers.

Python notes:
    str.isdigit() is also True for characters such as "²" that int() rejects,
    so an explicit set of ASCII digits is used instead.
"""

ASCII_DIGITS = "0123456789"


def calculate_digit_statistics(text: str) -> tuple[int, float | None]:
    """Return the sum and the mean of the ASCII digits in text."""
    total = 0
    count = 0
    for character in text:
        if character in ASCII_DIGITS:
            total += int(character)
            count += 1

    if count == 0:
        return total, None
    return total, total / count


def main() -> None:
    """Read a string and print the sum and average of its digits."""
    total, average = calculate_digit_statistics(input("Enter a string: "))
    print(f"Sum: {total}")
    if average is None:
        print("Avg: unavailable (no digits found)")
    else:
        print(f"Avg: {average:.2f}")


if __name__ == "__main__":
    main()
