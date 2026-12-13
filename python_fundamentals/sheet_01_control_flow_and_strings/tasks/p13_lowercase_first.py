"""P13: Lower-case characters first.

Problem:
    Rearrange the letters of a string so that every lower-case letter comes
    before every upper-case letter.

Input:
    A string of ASCII letters (a-z and A-Z).

Output:
    The rearranged string.

Constraints:
    - Letters of the same case keep their original relative order. Nothing is
      sorted alphabetically.
    - Empty input gives an empty string.
    - Any other character raises ValueError.
    - Practise classifying characters with islower() and isupper().

Example:
    "PyNaTive" -> "yaivePNT"

Learning objectives:
    - Classify characters.
    - Partition a sequence while keeping its order.
"""


def arrange_lowercase_first(text: str) -> str:
    """Return text with lower-case letters ahead of upper-case letters."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement arrange_lowercase_first()")


def main() -> None:
    """Read a string of letters and print the rearranged string."""
    text = input("Enter letters: ")
    print(arrange_lowercase_first(text))


if __name__ == "__main__":
    main()
