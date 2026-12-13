"""P11: Create an acronym.

Problem:
    Make a short form of a phrase from the first character of each word.

Input:
    A string of words separated by whitespace.

Output:
    The first characters, in word order, converted to upper case.

Constraints:
    - Any amount of whitespace may separate or surround the words.
    - Empty or whitespace-only input gives an empty string.
    - Words are ordinary words; punctuation gets no special treatment.
    - Practise with an explicit loop first.

Example:
    "Data science mentorship program" -> "DSMP"

Learning objectives:
    - Split a string into words.
    - Index into a string and change its case.
    - Join pieces into one string.
"""


def create_acronym(text: str) -> str:
    """Return the upper-case initials of the words in text."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement create_acronym()")


def main() -> None:
    """Read a phrase and print its acronym."""
    text = input("Enter a phrase: ")
    print(create_acronym(text))


if __name__ == "__main__":
    main()
