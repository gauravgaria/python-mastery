"""P17: Reverse the words of a string.

Problem:
    Put the words of a sentence in the opposite order. The characters inside
    each word stay as they are.

Input:
    A string of words separated by whitespace.

Output:
    The words in reverse order, separated by single spaces.

Constraints:
    - Leading, trailing and repeated whitespace is not preserved.
    - Empty or whitespace-only input gives an empty string.

Examples:
    "geeks quiz practice code" -> "code practice quiz geeks"
    "my name is laxmi"         -> "laxmi is name my"

Learning objectives:
    - Split a sentence into words and join them again.
    - Walk through a sequence backwards.
"""


def reverse_words(text: str) -> str:
    """Return the words of text in reverse order."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement reverse_words()")


def main() -> None:
    """Read a sentence and print its words in reverse order."""
    print(reverse_words(input("Enter a sentence: ")))


if __name__ == "__main__":
    main()
