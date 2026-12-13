"""P18: Uncommon words of two sentences (reference solution).

Algorithm:
    A word is uncommon exactly when its total count over both sentences is 1.
    Count all words in a dictionary, then keep those counted once. A dictionary
    keeps keys in insertion order, so the result follows first appearance.

    A symmetric difference of two sets is not enough: it would keep a word that
    is repeated inside one sentence only.

Examples:
    find_uncommon_words("apple banana mango", "banana fruits mango")
        -> ["apple", "fruits"]
    find_uncommon_words("s s", "t") -> ["t"]

Complexity:
    For L characters in total, splitting and hashing the words take O(L) time on
    average. Heavy hash collisions can make dictionary operations slower. The
    words and counts use O(L) space.

Python notes:
    Insertion order of dict has been a language guarantee since Python 3.7.
    collections.Counter is a dict subclass built for counting.
"""

from collections import Counter


def find_uncommon_words(first: str, second: str) -> list[str]:
    """Return the words that occur exactly once across both sentences."""
    counts: dict[str, int] = {}
    for word in first.split() + second.split():
        counts[word] = counts.get(word, 0) + 1

    return [word for word, count in counts.items() if count == 1]


def find_uncommon_words_with_counter(first: str, second: str) -> list[str]:
    """Standard-library alternative using collections.Counter."""
    counts = Counter(first.split() + second.split())
    return [word for word, count in counts.items() if count == 1]


def main() -> None:
    """Read two sentences and print their uncommon words."""
    first = input("Enter the first sentence: ")
    second = input("Enter the second sentence: ")
    print(find_uncommon_words(first, second))


if __name__ == "__main__":
    main()
