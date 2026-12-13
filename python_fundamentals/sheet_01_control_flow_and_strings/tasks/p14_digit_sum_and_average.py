"""P14: Sum and average of the digits in a string.

Problem:
    Find the digits in an alphanumeric string, add them up and compute their
    arithmetic mean. Every digit counts as a separate number.

Input:
    A string.

Output:
    A tuple (total, average). average is None when there are no digits.

Constraints:
    - Only the ASCII digits 0-9 count. All other characters are ignored.
    - Zero digits count towards the average.
    - With no digits, return (0, None).

Example:
    "hel123O4every093" -> (22, 22 / 7)
    The digits are 1, 2, 3, 4, 0, 9, 3. The letter O is not a zero.

Learning objectives:
    - Classify characters and convert digits to integers.
    - Keep a sum and a count.
    - Represent "no value" without dividing by zero.
"""


def calculate_digit_statistics(text: str) -> tuple[int, float | None]:
    """Return the sum and the mean of the ASCII digits in text."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement calculate_digit_statistics()")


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
