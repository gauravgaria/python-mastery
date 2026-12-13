"""P12: Insert a string at the midpoint of another.

Problem:
    Place the whole of a second string in the middle of a first string.

Input:
    Two strings, first and second.

Output:
    A new string with second inserted into first.

Constraints:
    - The insertion point is len(first) // 2 characters from the start, so for
      an odd length the left part is the shorter one.
    - Either string may be empty.
    - Practise with slicing.

Example:
    first = "campusx", second = "data" -> "camdatapusx"

Learning objectives:
    - Read slice boundaries correctly.
    - Use floor division to find a midpoint.
    - Build new strings instead of changing existing ones.
"""


def insert_at_middle(first: str, second: str) -> str:
    """Return first with second inserted at its midpoint."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement insert_at_middle()")


def main() -> None:
    """Read two strings and print the combined string."""
    first = input("Enter the first string: ")
    second = input("Enter the second string: ")
    print(insert_at_middle(first, second))


if __name__ == "__main__":
    main()
