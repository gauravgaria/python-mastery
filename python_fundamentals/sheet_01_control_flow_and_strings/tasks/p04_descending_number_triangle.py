"""P04: Descending number triangle.

Problem:
    Build a triangle with n rows. Counting from 1, row i holds the numbers from
    i down to 1.

Input:
    An integer n, the number of rows.

Output:
    A list of strings, one per row, from the shortest row to the longest.

Constraints:
    - n >= 0. For n == 0 return an empty list.
    - A negative n raises ValueError.
    - Numbers in a row are separated by one space, with no trailing space.
    - Rows are contiguous: there are no blank lines between them.
    - Practise with nested for loops.

Example (n = 5):
    1
    2 1
    3 2 1
    4 3 2 1
    5 4 3 2 1

Learning objectives:
    - Run the outer and inner loops in different directions.
    - Let the inner loop's bounds depend on the outer loop variable.
"""


def generate_number_triangle(n: int) -> list[str]:
    """Return the rows of the descending number triangle of height n."""
    # TODO: Write your implementation here.
    raise NotImplementedError("Implement generate_number_triangle()")


def main() -> None:
    """Read n and print the triangle."""
    n = int(input("Enter n: "))
    for row in generate_number_triangle(n):
        print(row)


if __name__ == "__main__":
    main()
