"""P13: Lower-case characters first (reference solution).

Algorithm:
    Walk through the text once, appending each letter to a lower-case list or an
    upper-case list, then join the two. Appending preserves the original order
    inside each group. This is a stable partition.

    Sorting is not the same thing: sorted() without a key would reorder the
    letters alphabetically and put upper case first.

Examples:
    arrange_lowercase_first("PyNaTive") -> "yaivePNT"
    arrange_lowercase_first("")         -> ""

Complexity:
    O(n) time. The two lists use O(n) auxiliary space, and the result is O(n).

Python notes:
    islower() and isupper() accept many non-ASCII letters. The isascii() check
    limits this function to a-z and A-Z, as the contract requires.
"""


def arrange_lowercase_first(text: str) -> str:
    """Return text with lower-case letters ahead of upper-case letters."""
    lowercase: list[str] = []
    uppercase: list[str] = []
    for character in text:
        if character.isascii() and character.islower():
            lowercase.append(character)
        elif character.isascii() and character.isupper():
            uppercase.append(character)
        else:
            raise ValueError(f"only ASCII letters are allowed, got {character!r}")
    return "".join(lowercase) + "".join(uppercase)


def main() -> None:
    """Read a string of letters and print the rearranged string."""
    text = input("Enter letters: ")
    print(arrange_lowercase_first(text))


if __name__ == "__main__":
    main()
