"""P18: Uncommon words of two sentences.

Problem:
    A word is uncommon when it appears exactly once in one sentence and not at
    all in the other. List the uncommon words of two sentences.

Input:
    Two strings of lower-case words separated by whitespace.

Output:
    A list of the uncommon words.

Constraints:
    - Order the words by where they first appear, reading the first sentence and
      then the second.
    - Either sentence may be empty.
    - Practise counting with a dictionary.

Example:
    first = "apple banana mango", second = "banana fruits mango"
    -> ["apple", "fruits"]

Learning objectives:
    - Count how often each item occurs.
    - Rely on the order in which a dictionary keeps its keys.
"""


def find_uncommon_words(first: str, second: str) -> list[str]:
    """Return the words that occur exactly once across both sentences."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement find_uncommon_words()")


def main() -> None:
    """Read two sentences and print their uncommon words."""
    first = input("Enter the first sentence: ")
    second = input("Enter the second sentence: ")
    print(find_uncommon_words(first, second))


if __name__ == "__main__":
    main()
