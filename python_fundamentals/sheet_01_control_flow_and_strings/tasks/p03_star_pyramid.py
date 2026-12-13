"""P03: Centered star pyramid.

Problem:
    Build a centered pyramid of stars with n rows. Counting from 1, row i holds
    2*i - 1 stars.

Input:
    An integer n, the number of rows.

Output:
    A list of strings, one per row, from the top of the pyramid to its base.

Constraints:
    - n >= 0. For n == 0 return an empty list.
    - A negative n raises ValueError.
    - Stars in a row are separated by one space.
    - Row i starts with 2*(n - i) spaces, so the base row has none.
    - No trailing spaces.

Example (n = 5):
            *
          * * *
        * * * * *
      * * * * * * *
    * * * * * * * * *

    (The base row starts in the first column of the output.)

Learning objectives:
    - Work out how padding and content depend on the row number.
    - Build one row from two separately counted parts.
"""


def generate_star_pyramid(n: int) -> list[str]:
    """Return the rows of a centered star pyramid of height n."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement generate_star_pyramid()")


def main() -> None:
    """Read n and print the pyramid."""
    n = int(input("Enter n: "))
    for row in generate_star_pyramid(n):
        print(row)


if __name__ == "__main__":
    main()
