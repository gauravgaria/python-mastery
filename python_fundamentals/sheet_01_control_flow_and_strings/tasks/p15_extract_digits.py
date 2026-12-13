"""P15: Keep only the digits of a string.

Problem:
    Remove every character that is not a digit.

Input:
    A string.

Output:
    A string made of the ASCII digits 0-9 found in the input.

Constraints:
    - The digits keep their original order, including leading zeros.
    - The result is a string, not an integer.
    - With no digits, the result is an empty string.

Example:
    "I am 25 years and 10 months old" -> "2510"

Learning objectives:
    - Iterate over the characters of a string.
    - Filter characters and collect the ones to keep.
"""


def extract_digits(text: str) -> str:
    """Return the ASCII digits of text, in order."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement extract_digits()")


def main() -> None:
    """Read a string and print its digits."""
    print(extract_digits(input("Enter a string: ")))


if __name__ == "__main__":
    main()
