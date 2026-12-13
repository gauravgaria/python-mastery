"""P12: Insert a string at the midpoint of another (reference solution).

Algorithm:
    Cut the first string at len(first) // 2 and place the second string between
    the two pieces. For an odd length the left piece is the shorter one.

Examples:
    insert_at_middle("campusx", "data") -> "camdatapusx"
    insert_at_middle("abc", "-")        -> "a-bc"

Complexity:
    For lengths n and m, the slices and the concatenation copy characters, so
    time and output space are O(n + m). The two temporary slices use O(n).

Python notes:
    text[:i] and text[i:] never overlap and together give the whole string.
    Strings are immutable, so both inputs stay unchanged.
"""


def insert_at_middle(first: str, second: str) -> str:
    """Return first with second inserted at its midpoint."""
    middle = len(first) // 2
    return first[:middle] + second + first[middle:]


def main() -> None:
    """Read two strings and print the combined string."""
    first = input("Enter the first string: ")
    second = input("Enter the second string: ")
    print(insert_at_middle(first, second))


if __name__ == "__main__":
    main()
