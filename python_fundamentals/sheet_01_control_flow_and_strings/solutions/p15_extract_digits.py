"""P15: Keep only the digits of a string (reference solution).

Algorithm:
    Walk through the text and collect every ASCII digit, then join them.

    The result stays a string: converting to int would drop leading zeros and
    would fail when there are no digits.

Examples:
    extract_digits("I am 25 years and 10 months old") -> "2510"
    extract_digits("id 007") -> "007"

Complexity:
    O(n) time. With d digits found, the list and the result use O(d) space.

Python notes:
    "".join(list) builds the result in one pass. Adding to a string inside the
    loop may copy it again and again.
"""

ASCII_DIGITS = "0123456789"


def extract_digits(text: str) -> str:
    """Return the ASCII digits of text, in order."""
    digits: list[str] = []
    for character in text:
        if character in ASCII_DIGITS:
            digits.append(character)
    return "".join(digits)


def extract_digits_with_join(text: str) -> str:
    """Pythonic alternative using a generator expression."""
    return "".join(character for character in text if character in ASCII_DIGITS)


def main() -> None:
    """Read a string and print its digits."""
    print(extract_digits(input("Enter a string: ")))


if __name__ == "__main__":
    main()
