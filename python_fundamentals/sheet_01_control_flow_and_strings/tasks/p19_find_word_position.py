"""P19: Position of a word in a sentence.

Problem:
    Find which word of a sentence is the first one equal to a target word.

Input:
    A sentence, and a target that is a single non-empty word.

Output:
    The position of the first match, counting words from 1, or -1 if the target
    is not there.

Constraints:
    - Words are separated by whitespace. Punctuation is part of a word.
    - Compare whole words, case-sensitively.
    - A target that is empty, or is not exactly one word, raises ValueError.
    - Do not use str.find(), str.index() or list.index(), directly or through
      another shortcut.

Example:
    sentence = "We can learn data science through campusx mentorship program."
    target = "campusx" -> 7

Learning objectives:
    - Search a sequence by looping over it.
    - Count positions while iterating.
    - Tell a word position apart from a character offset.
"""


def find_word_position(sentence: str, target: str) -> int:
    """Return the 1-based word position of target in sentence, or -1."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement find_word_position()")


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
