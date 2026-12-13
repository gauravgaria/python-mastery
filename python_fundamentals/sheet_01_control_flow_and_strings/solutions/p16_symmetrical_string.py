"""P16: Symmetrical string (reference solution).

Algorithm:
    An odd length cannot split into two equal halves. Otherwise slice the string
    in the middle and compare the two parts.

    Symmetry is not the palindrome property. "khokho" is symmetrical but not a
    palindrome; "abba" is a palindrome but not symmetrical; "aaaa" is both.

Examples:
    is_symmetrical("khokho") -> True
    is_symmetrical("abba")   -> False
    is_symmetrical("")       -> True

Complexity:
    O(n) time. The two slices are copies, so auxiliary space is O(n). The
    index-based alternative needs only O(1) auxiliary space.

Python notes:
    String comparison is case-sensitive. Slicing copies the selected characters,
    so it is not a constant-time operation.
"""


def is_symmetrical(text: str) -> bool:
    """Return True if both halves of text are identical."""
    if len(text) % 2 != 0:
        return False

    half = len(text) // 2
    return text[:half] == text[half:]


def is_symmetrical_by_index(text: str) -> bool:
    """Space-saving alternative: compare matching positions of both halves."""
    if len(text) % 2 != 0:
        return False

    half = len(text) // 2
    return all(text[index] == text[half + index] for index in range(half))


def main() -> None:
    """Read a string and report whether it is symmetrical."""
    if is_symmetrical(input("Enter a string: ")):
        print("The entered string is symmetrical")
    else:
        print("The entered string is not symmetrical")


if __name__ == "__main__":
    main()
