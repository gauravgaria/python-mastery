"""P20: Remove duplicate characters.

Problem:
    Keep only the first occurrence of every character in a string.

Input:
    A string.

Output:
    A string without repeated characters.

Constraints:
    - Characters stay in the order in which they first appear.
    - Upper and lower case are different characters.
    - Spaces and punctuation are ordinary characters.
    - Empty input gives an empty string.

Examples:
    "programming" -> "progamin"
    "banana"      -> "ban"

Learning objectives:
    - Remember what has already been seen.
    - Choose a collection that suits membership tests.
    - Preserve order while removing repeats.
"""


def remove_duplicate_characters(text: str) -> str:
    """Return text with only the first occurrence of each character."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement remove_duplicate_characters()")


def main() -> None:
    """Read a string and print it without repeated characters."""
    print(remove_duplicate_characters(input("Enter a string: ")))


if __name__ == "__main__":
    main()
