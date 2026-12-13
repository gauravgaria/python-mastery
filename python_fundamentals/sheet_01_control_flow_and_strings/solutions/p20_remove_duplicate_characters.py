"""P20: Remove duplicate characters (reference solution).

Algorithm:
    Walk through the text with a set of characters already seen. Keep a
    character only the first time, and record it in the set. The set answers
    "seen before?" quickly; the list keeps the order.

Examples:
    remove_duplicate_characters("programming") -> "progamin"
    remove_duplicate_characters("banana")      -> "ban"

Complexity:
    With n characters of which k are distinct, O(n) time on average, because a
    set lookup is O(1) on average and not in the worst case. The set uses O(k)
    auxiliary space and the result O(k).

    Searching a list of kept characters instead would cost O(n*k) time.

Python notes:
    "".join(set(text)) does not work: a set has no defined order to rely on.
    dict keys are unique and keep insertion order, which gives the short
    alternative below.
"""


def remove_duplicate_characters(text: str) -> str:
    """Return text with only the first occurrence of each character."""
    seen: set[str] = set()
    kept: list[str] = []
    for character in text:
        if character not in seen:
            seen.add(character)
            kept.append(character)
    return "".join(kept)


def remove_duplicate_characters_with_dict(text: str) -> str:
    """Pythonic alternative: dictionary keys keep first-appearance order."""
    return "".join(dict.fromkeys(text))


def main() -> None:
    """Read a string and print it without repeated characters."""
    print(remove_duplicate_characters(input("Enter a string: ")))


if __name__ == "__main__":
    main()
