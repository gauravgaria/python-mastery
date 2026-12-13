# Sheet 01 revision notes

[Sheet overview](README.md) · [Interview questions](INTERVIEW.md)

- [Group A: control flow and patterns](#group-a-control-flow-and-patterns)
- [Group B: mathematical programming](#group-b-mathematical-programming)
- [Group C: strings and collections](#group-c-strings-and-collections)

## Group A: control flow and patterns

### range()

| Call | Values |
| --- | --- |
| `range(stop)` | `range(4)` → 0, 1, 2, 3 |
| `range(start, stop)` | `range(2, 5)` → 2, 3, 4 |
| `range(start, stop, step)` | `range(1, 10, 3)` → 1, 4, 7 |

- `stop` is never included.
- A negative step counts down: `range(5, 0, -1)` → 5, 4, 3, 2, 1. To include 0, stop
  at -1.
- A step that points away from `stop` gives an empty range, not an error:
  `list(range(1, 5, -1))` is `[]`. A step of 0 raises `ValueError`.

### Nested loops

The inner loop runs completely for every pass of the outer loop. Its bounds may use
the outer variable, which is how triangles are built:

```python
for start in range(3, 0, -1):
    for value in range(start, 0, -1):
        print(value, end=" ")
    print()
```

Dry run of P01 with `n = 3`:

| Outer `start` | Inner values | Row |
| --- | --- | --- |
| 3 | 3, 2, 1 | `3 2 1` |
| 2 | 2, 1 | `2 1` |
| 1 | 1 | `1` |

### Loop variables and accumulators

- A `for` loop assigns its variable. The variable does not exist before the loop
  first assigns it, and it keeps its last value afterwards.
- An accumulator is created before the loop and updated inside it: a list for a row,
  a number for a sum. Initialize it in the right place: the row list of a pattern
  belongs inside the outer loop, the list of rows outside it.

### Exact output

- `" ".join(values)` puts spaces only between items. Printing `value + " "` in a
  loop leaves a trailing space.
- `join()` needs strings, so convert numbers with `str()`.
- For centering, separate the padding from the content and derive both from the row
  number. In P03 row `i` of `n` is `2*(n - i)` spaces and `2*i - 1` stars.

### Common off-by-one errors

| Mistake | Effect |
| --- | --- |
| `range(1, n)` when `n` is meant to be included | One row or term short |
| `range(n, 1, -1)` to count down to 1 | The 1 is missing |
| Starting the descending half of P02 at `n` | The widest row appears twice |
| `range(n - 1, 0, -1)` for `n` rows | Only `n - 1` rows |

### The original P01 attempt

The attempt supplied with the exercise was:

```python
for i in range(n-1,0, i):
  for j in range(i+1, 1):
    print(f"{j} + ' '")

  print("")
```

1. **`i` is used before it exists.** `range(n-1, 0, i)` needs a value of `i` for the
   step before the loop has assigned one. In a fresh run this raises `NameError`.
2. **The step should be `-1`.** The loop counts down by one.
3. **The outer range starts one too low.** Starting at `n - 1` gives only `n - 1`
   rows.
4. **The inner range is empty.** `range(i+1, 1)` counts upwards from `i + 1` to a
   stop of 1, so for any `i >= 0` it yields nothing. It should count down from the
   start of the row to 1.
5. **The f-string prints punctuation literally.** Only `{j}` is evaluated, so for
   `j = 5` the text is `5 + ' '`. Use `print(j, end=" ")`, or better, join the row.

Even with `i` defined as `-1` beforehand, the attempt prints only blank lines,
because of point 4.

## Group B: mathematical programming

### Operators

| Operator | Meaning | Example |
| --- | --- | --- |
| `**` | Exponentiation (`^` is bitwise XOR) | `2 ** 3` → 8 |
| `/` | True division, gives a float for integers | `7 / 2` → 3.5 |
| `//` | Floor division, rounds towards minus infinity | `-7 // 2` → -4 |
| `%` | Remainder, takes the sign of the divisor | `-7 % 2` → 1 |

For any non-zero `b`, integers satisfy `a == (a // b) * b + a % b`.

### Series and accumulators

- P05 starts its total at the literal first term 1, then loops from `k = 2`.
- Computing `x**k` in every step is simple. Keeping `power *= x` does less work and
  is the usual optimization.

### Approximation and precision

- **Truncation error** comes from stopping a series early. **Rounding error** comes
  from storing values in a finite number of bits.
- `0.1 + 0.2 == 0.3` is `False`. Compare floats with a tolerance:
  `math.isclose(0.1 + 0.2, 0.3)`, or `assertAlmostEqual` in tests.
- `math.isclose()` with its default relative tolerance never treats a non-zero value
  as close to 0; pass `abs_tol` for that case.
- Every ordering comparison with NaN is `False`, so `x <= 0` does not reject it.
  Use `math.isfinite(x)`.

P06 with seven terms, `t = (x - 1) / x`:

| `x` | Approximation | `math.log(x)` |
| --- | --- | --- |
| 1.1 | 0.095310 | 0.095310 |
| 2 | 0.692262 | 0.693147 |
| 10 | 1.987025 | 2.302585 |

The infinite series converges to `ln(x)` for `x >= 0.5`, only conditionally at 0.5.
Below 0.5 it diverges, even though seven terms can still be added.

### Arbitrary-precision integers

Python integers grow as needed, so they do not overflow. The price is that
arithmetic on very large values is no longer constant time.

Dry run of P07 with `n = 4`:

| Previous term | `term * 10 + 2` | Total |
| --- | --- | --- |
| 0 | 2 | 2 |
| 2 | 22 | 24 |
| 22 | 222 | 246 |
| 222 | 2222 | 2468 |

### Decimal to binary

Divide by 2 until nothing is left; the remainders are the bits, lowest first.

| `number` | `number % 2` | `number // 2` |
| --- | --- | --- |
| 10 | 0 | 5 |
| 5 | 1 | 2 |
| 2 | 0 | 1 |
| 1 | 1 | 0 |

Read the remainders from bottom to top: `1010`. `int("1010", 2)` converts back.

### Permutations and combinations

| | Order matters | Count for 2 of `{1, 2, 3}` |
| --- | --- | --- |
| Permutation | Yes | 6: `(1,2)` and `(2,1)` differ |
| Combination | No | 3: `{1,2}`, `{1,3}`, `{2,3}` |

All `n` values can be ordered in `n!` ways, which grows very fast: 4! = 24,
10! = 3,628,800.

### Euclidean GCD

`gcd(a, b) == gcd(b, a % b)`, and `gcd(a, 0) == a`. HCF is another name for GCD.

| `divisor` | `remainder` |
| --- | --- |
| 12 | 18 |
| 18 | 12 |
| 12 | 6 |
| 6 | 0 |

The GCD of 12 and 18 is 6, and the LCM is `12 // 6 * 18 = 36`. Check for zero before
dividing: `gcd(0, 0)` is 0.

## Group C: strings and collections

### Immutability, indexing and slicing

- A string cannot be changed. `text[0] = "a"` raises `TypeError`; methods such as
  `upper()` return new strings.
- `text[i]` raises `IndexError` out of range. Slices never do: `"abc"[1:99]` is
  `"bc"`.
- `text[:i] + text[i:] == text` for any `i`.
- `text[::-1]` reverses. A slice copies the characters it selects.

### split() and join()

- `"  a  b ".split()` → `['a', 'b']`: any run of whitespace, no empty strings.
- `"  a  b ".split(" ")` → `['', '', 'a', '', 'b', '']`: every single space splits.
- `"".split()` → `[]`, while `"".split(" ")` → `['']`.
- `"-".join(["a", "b"])` → `"a-b"`.

### Character classification and Unicode

A Python string is a sequence of Unicode code points, so "letter" and "digit" cover
far more than ASCII.

| Character | `isdecimal()` | `isdigit()` | `isnumeric()` | `int()` |
| --- | --- | --- | --- | --- |
| `"5"` | True | True | True | 5 |
| `"٥"` (Arabic-Indic five) | True | True | True | 5 |
| `"²"` | False | True | True | `ValueError` |
| `"½"` | False | False | True | `ValueError` |

- These methods return `False` for `""`, and for signs and decimal points.
- To accept only ASCII digits, test `character in "0123456789"`.
- `islower()` and `isupper()` accept letters such as `é`. Add `isascii()` to limit
  them to a-z and A-Z.
- `upper()` may change the length: `"ß".upper()` is `"SS"`.

### Sets and dictionaries

- A set answers `x in seen` in constant time **on average**. A list must scan.
- A dictionary counts frequencies: `counts[word] = counts.get(word, 0) + 1`.
- Dictionaries keep **insertion order** (a language guarantee). Sets have no order
  you can rely on.

Dry run of P18 on `"apple banana mango"` and `"banana fruits mango"`:

| Word | apple | banana | mango | fruits |
| --- | --- | --- | --- | --- |
| Count | 1 | 2 | 2 | 1 |

Words counted once, in insertion order: `['apple', 'fruits']`.

Dry run of P20 on `"banana"`:

| Character | Seen before? | Kept so far |
| --- | --- | --- |
| `b` | No | `b` |
| `a` | No | `ba` |
| `n` | No | `ban` |
| `a`, `n`, `a` | Yes | `ban` |

### Stable order

An operation is **stable** when items that are equal for its purpose keep their
relative order. P13 partitions by case in a stable way; P20 keeps first occurrences.

### enumerate()

```python
for position, word in enumerate("we learn".split(), start=1):
    print(position, word)  # 1 we, then 2 learn
```

It avoids a separate counter. A word position is not a character offset.

### Symmetry and palindromes

| String | Symmetrical (halves equal) | Palindrome (reads the same backwards) |
| --- | --- | --- |
| `khokho` | Yes | No |
| `abba` | No | Yes |
| `aaaa` | Yes | Yes |
| `abc` | No | No |

### Building strings and complexity

- Collect pieces in a list and `join()` once. Repeated `result += piece` can copy
  the growing string each time, which is O(n²) in the worst case.
- Slicing, `split()` and `join()` take time and space proportional to the data they
  copy.
- **Output space** is the size of what you return. **Auxiliary space** is what you
  need on top of it while computing.
