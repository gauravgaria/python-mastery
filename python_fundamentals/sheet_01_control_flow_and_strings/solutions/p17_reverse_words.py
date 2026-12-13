"""P17: Reverse the words of a string (reference solution).

Algorithm:
    Split the text into words, visit them from the last index to the first, and
    join them with single spaces. Only the order of the words changes, not the
    characters inside them.

Examples:
    reverse_words("my name is laxmi") -> "laxmi is name my"
    reverse_words("  two   words ")   -> "words two"

Complexity:
    For a text of length n, O(n) time. The word lists use O(n) auxiliary space
    and the result is O(n).

Python notes:
    range(len(words) - 1, -1, -1) stops before -1, so index 0 is included. The
    slice words[::-1] creates a reversed copy in one step. Reversing the whole
    string with text[::-1] would reverse the characters too.
"""


def reverse_words(text: str) -> str:
    """Return the words of text in reverse order."""
    words = text.split()
    reversed_words: list[str] = []
    for index in range(len(words) - 1, -1, -1):
        reversed_words.append(words[index])
    return " ".join(reversed_words)


def reverse_words_by_slicing(text: str) -> str:
    """Pythonic alternative using a negative slice step."""
    return " ".join(text.split()[::-1])


def main() -> None:
    """Read a sentence and print its words in reverse order."""
    print(reverse_words(input("Enter a sentence: ")))


if __name__ == "__main__":
    main()
