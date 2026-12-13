"""P11: Create an acronym (reference solution).

Algorithm:
    Split the text into words, take the first character of each in upper case,
    and join the characters.

Examples:
    create_acronym("Data science mentorship program") -> "DSMP"
    create_acronym("   ") -> ""

Complexity:
    For a text of length n, splitting and joining take O(n) time. The list of
    words uses O(n) auxiliary space.

Python notes:
    split() without arguments treats any run of whitespace as one separator and
    never returns empty strings, so word[0] is safe. upper() follows Unicode
    rules and may return more than one character: "ß".upper() is "SS".
"""


def create_acronym(text: str) -> str:
    """Return the upper-case initials of the words in text."""
    initials: list[str] = []
    for word in text.split():
        initials.append(word[0].upper())
    return "".join(initials)


def create_acronym_with_join(text: str) -> str:
    """Pythonic alternative using a generator expression."""
    return "".join(word[0].upper() for word in text.split())


def main() -> None:
    """Read a phrase and print its acronym."""
    text = input("Enter a phrase: ")
    print(create_acronym(text))


if __name__ == "__main__":
    main()
