"""P16: Symmetrical string.

Problem:
    A string is symmetrical when its first half and its second half are the
    same. Decide whether a string is symmetrical.

Input:
    A string.

Output:
    True if the two halves are identical, otherwise False.

Constraints:
    - Compare the halves; do not reverse the string.
    - The comparison is case-sensitive and counts every character.
    - A string of odd length has no two equal halves, so the result is False.
    - The empty string is symmetrical.

Examples:
    "khokho" -> True   ("kho" and "kho")
    "abba"   -> False  ("ab" and "ba")

Learning objectives:
    - Split a string into halves.
    - Tell symmetry apart from being a palindrome.
"""


def is_symmetrical(text: str) -> bool:
    """Return True if both halves of text are identical."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement is_symmetrical()")


def main() -> None:
    """Read a string and report whether it is symmetrical."""
    if is_symmetrical(input("Enter a string: ")):
        print("The entered string is symmetrical")
    else:
        print("The entered string is not symmetrical")


if __name__ == "__main__":
    main()
