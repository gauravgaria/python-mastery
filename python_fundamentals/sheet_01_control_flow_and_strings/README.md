# Sheet 01: Control flow, mathematical programming and strings

Twenty exercises that move from loop-built patterns, through numeric problems, to
string and collection handling.

| | |
| --- | --- |
| Sheet identifier | `SHEET-01` |
| Source | CampusX Python learning material, Session 3 (`session_3_task.ipynb`) |
| Contents | 20 practice modules, 20 reference solutions, 20 test modules |
| Revision | [Notes](NOTES.md) and [interview questions](INTERVIEW.md) |

The exercises are based on the CampusX session. The problem summaries, code, tests,
notes and answers here were written for this repository, with AI assistance. The
reference solutions are not anyone's independent coursework. This repository is not
affiliated with or endorsed by CampusX. See
[third-party notices](../../THIRD_PARTY_NOTICES.md).

## Learning objectives

- Drive loops with `range()`, including nested and descending loops.
- Keep accumulators and translate a formula or series into code.
- Work with `//`, `%`, `**`, floating-point values and large integers.
- Split, join, slice and classify strings.
- Choose between lists, sets and dictionaries, and preserve order.
- State time and space complexity and test the edge cases.

## Problem index

| ID | Problem | Practice | Solution | Tests |
| --- | --- | --- | --- | --- |
| P01 | Reverse number pattern | [task](tasks/p01_reverse_number_pattern.py) | [solution](solutions/p01_reverse_number_pattern.py) | [tests](tests/test_p01_reverse_number_pattern.py) |
| P02 | Increasing and decreasing star pattern | [task](tasks/p02_diamond_star_pattern.py) | [solution](solutions/p02_diamond_star_pattern.py) | [tests](tests/test_p02_diamond_star_pattern.py) |
| P03 | Centered star pyramid | [task](tasks/p03_star_pyramid.py) | [solution](solutions/p03_star_pyramid.py) | [tests](tests/test_p03_star_pyramid.py) |
| P04 | Descending number triangle | [task](tasks/p04_descending_number_triangle.py) | [solution](solutions/p04_descending_number_triangle.py) | [tests](tests/test_p04_descending_number_triangle.py) |
| P05 | Power series summation | [task](tasks/p05_power_series_sum.py) | [solution](solutions/p05_power_series_sum.py) | [tests](tests/test_p05_power_series_sum.py) |
| P06 | Natural logarithm approximation | [task](tasks/p06_natural_log_approximation.py) | [solution](solutions/p06_natural_log_approximation.py) | [tests](tests/test_p06_natural_log_approximation.py) |
| P07 | Repeated-digit series | [task](tasks/p07_repeated_digit_series.py) | [solution](solutions/p07_repeated_digit_series.py) | [tests](tests/test_p07_repeated_digit_series.py) |
| P08 | Unique permutations of four values | [task](tasks/p08_unique_permutations.py) | [solution](solutions/p08_unique_permutations.py) | [tests](tests/test_p08_unique_permutations.py) |
| P09 | Decimal to binary conversion | [task](tasks/p09_decimal_to_binary.py) | [solution](solutions/p09_decimal_to_binary.py) | [tests](tests/test_p09_decimal_to_binary.py) |
| P10 | GCD and LCM | [task](tasks/p10_gcd_and_lcm.py) | [solution](solutions/p10_gcd_and_lcm.py) | [tests](tests/test_p10_gcd_and_lcm.py) |
| P11 | Create an acronym | [task](tasks/p11_create_acronym.py) | [solution](solutions/p11_create_acronym.py) | [tests](tests/test_p11_create_acronym.py) |
| P12 | Insert a string at the midpoint | [task](tasks/p12_insert_string_at_middle.py) | [solution](solutions/p12_insert_string_at_middle.py) | [tests](tests/test_p12_insert_string_at_middle.py) |
| P13 | Lower-case characters first | [task](tasks/p13_lowercase_first.py) | [solution](solutions/p13_lowercase_first.py) | [tests](tests/test_p13_lowercase_first.py) |
| P14 | Sum and average of digits | [task](tasks/p14_digit_sum_and_average.py) | [solution](solutions/p14_digit_sum_and_average.py) | [tests](tests/test_p14_digit_sum_and_average.py) |
| P15 | Keep only the digits | [task](tasks/p15_extract_digits.py) | [solution](solutions/p15_extract_digits.py) | [tests](tests/test_p15_extract_digits.py) |
| P16 | Symmetrical string | [task](tasks/p16_symmetrical_string.py) | [solution](solutions/p16_symmetrical_string.py) | [tests](tests/test_p16_symmetrical_string.py) |
| P17 | Reverse the words | [task](tasks/p17_reverse_words.py) | [solution](solutions/p17_reverse_words.py) | [tests](tests/test_p17_reverse_words.py) |
| P18 | Uncommon words of two sentences | [task](tasks/p18_uncommon_words.py) | [solution](solutions/p18_uncommon_words.py) | [tests](tests/test_p18_uncommon_words.py) |
| P19 | Position of a word | [task](tasks/p19_find_word_position.py) | [solution](solutions/p19_find_word_position.py) | [tests](tests/test_p19_find_word_position.py) |
| P20 | Remove duplicate characters | [task](tasks/p20_remove_duplicate_characters.py) | [solution](solutions/p20_remove_duplicate_characters.py) | [tests](tests/test_p20_remove_duplicate_characters.py) |

## How to practise

Run all commands from the repository root.

1. Read a module under `tasks/` and replace the `TODO` and its
   `NotImplementedError` with your implementation.
2. Run it directly and try some inputs.
3. Check it with the practice runner.
4. Compare it with the module of the same name under `solutions/`.

Run a task or a solution:

```bash
python3 python_fundamentals/sheet_01_control_flow_and_strings/tasks/p01_reverse_number_pattern.py
python3 python_fundamentals/sheet_01_control_flow_and_strings/solutions/p01_reverse_number_pattern.py
```

An untouched task raises `NotImplementedError` after reading its input, and its
practice check fails. That is expected.

<details>
<summary>Practice command for each problem</summary>

```bash
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p01_reverse_number_pattern
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p02_diamond_star_pattern
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p03_star_pyramid
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p04_descending_number_triangle
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p05_power_series_sum
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p06_natural_log_approximation
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p07_repeated_digit_series
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p08_unique_permutations
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p09_decimal_to_binary
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p10_gcd_and_lcm
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p11_create_acronym
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p12_insert_string_at_middle
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p13_lowercase_first
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p14_digit_sum_and_average
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p15_extract_digits
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p16_symmetrical_string
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p17_reverse_words
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p18_uncommon_words
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p19_find_word_position
python3 -m scripts.practice python_fundamentals.sheet_01_control_flow_and_strings p20_remove_duplicate_characters
```

</details>

## Tests

Test the reference solutions of this sheet:

```bash
python3 -m unittest discover -s python_fundamentals/sheet_01_control_flow_and_strings/tests -t . -v
```

Each test module checks whichever implementation is selected: `solutions/` by
default, `tasks/` under the practice runner. Tests for solution-only alternatives are
skipped in practice runs.

## Source corrections

Where the source is inconsistent or wrong, this sheet uses the corrected version.

| Problem | Source expectation | Why it is a problem | Used here |
| --- | --- | --- | --- |
| P01 | A supplied attempt at a solution | It cannot run and its ranges are wrong | An unsolved task; the attempt is [explained in the notes](NOTES.md#the-original-p01-attempt) |
| P03 | One row of the example is indented differently | The pyramid is not centered | Row `i` has `2*(n - i)` leading spaces |
| P04 | Rows shown with blank lines between them | Indistinct from Markdown paragraph spacing | Contiguous rows |
| P06 | The formula image gives the coefficient 1/2 to the third and fourth terms as well | That series does not approximate the logarithm | Coefficient `1/k` for term `k` |
| P08 | Asks for "combinations" | The example lists different orders | Permutations |
| P14 | Average `2.75` for the example input | The input has 7 digits summing to 22 | `22 / 7`, printed as `3.14` |

## Contracts and assumptions

These decisions belong to this repository. The source does not state them.

| Problem | Decision |
| --- | --- |
| P01–P04 | `n == 0` returns an empty list; negative `n` raises `ValueError` |
| P02 | The file name says "diamond"; the output is a left-aligned increasing-decreasing pattern |
| P05 | `n < 1` raises `ValueError`; inputs stay within float range; output shows 6 decimals |
| P06 | `x` must be positive and finite; values of `x` extremely close to 0 exceed float range |
| P07 | `n < 1` raises `ValueError` |
| P08 | Lexicographical order; no user input |
| P09 | Negative input raises `ValueError`; no `0b` prefix |
| P10 | Negative inputs use absolute values; `GCD(0, 0) = 0`; LCM is 0 if either input is 0 |
| P11 | Words are whitespace-separated; punctuation gets no special treatment |
| P13 | ASCII letters only; anything else raises `ValueError`; order within a case is kept |
| P14 | ASCII digits only; `(0, None)` without digits; `main()` shows 2 decimals |
| P15 | ASCII digits only; the result is a string |
| P16 | Odd length is not symmetrical; the empty string is; case-sensitive |
| P17 | Whitespace is normalized to single spaces |
| P18 | Lower-case words, not validated; order of first appearance |
| P19 | Case-sensitive whole tokens, punctuation included; `-1` if absent; an empty or multi-word target raises `ValueError` |
| P20 | Case-sensitive; spaces and punctuation count as characters |

Console input that is not a number, where a number is expected, raises the
`ValueError` of `int()` or `float()`.

## Learning references

- [More control flow tools](https://docs.python.org/3.12/tutorial/controlflow.html)
- [Ranges and string methods](https://docs.python.org/3.12/library/stdtypes.html)
- [Floating-point arithmetic](https://docs.python.org/3.12/tutorial/floatingpoint.html)
- [`math` module](https://docs.python.org/3.12/library/math.html)
- [`itertools.permutations`](https://docs.python.org/3.12/library/itertools.html#itertools.permutations)
- [`collections.Counter`](https://docs.python.org/3.12/library/collections.html#collections.Counter)
- [Unicode HOWTO](https://docs.python.org/3.12/howto/unicode.html)
