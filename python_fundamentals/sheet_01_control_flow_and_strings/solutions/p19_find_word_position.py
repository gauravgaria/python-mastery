"""P19: Position of a word in a sentence (reference solution).

Algorithm:
    Split the sentence into words and loop over them with a counter starting at
    1. Return the counter at the first word equal to the target, or -1 when the
    loop ends without a match.

Examples:
    find_word_position("a b a b", "b")      -> 2
    find_word_position("concatenate", "cat") -> -1

Complexity:
    For a sentence of length n, splitting and comparing take O(n) time. The word
    list uses O(n) auxiliary space.

Python notes:
    enumerate(words, start=1) yields (position, word) pairs. A word position is
    not a character offset: in "a cat", "cat" is word 2 and starts at offset 2,
    while in "bird cat" it is still word 2 but starts at offset 5.
"""


def find_word_position(sentence: str, target: str) -> int:
    """Return the 1-based word position of target in sentence, or -1."""
    if target.split() != [target]:
        raise ValueError("target must be a single non-empty word")

    for position, word in enumerate(sentence.split(), start=1):
        if word == target:
            return position
    return -1


def main() -> None:
    """Read a sentence and a word and print where the word is."""
    sentence = input("Sentence: ")
    target = input("Word: ")
    position = find_word_position(sentence, target)
    if position == -1:
        print("Word not found.")
    else:
        print(f"Location of the word is {position}.")


if __name__ == "__main__":
    main()
