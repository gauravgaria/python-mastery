# Sheet 01 interview questions

[Sheet overview](README.md) · [Revision notes](NOTES.md)

Behavior marked **CPython** is a detail of the reference interpreter, not a promise of
the Python language.

- [Beginner](#beginner)
- [Intermediate](#intermediate)
- [Advanced and internals](#advanced-and-internals)

## Beginner

### Q1. What are the arguments of `range()`?

`range(stop)`, `range(start, stop)` and `range(start, stop, step)`. `start` defaults
to 0, `step` to 1, and `stop` is excluded. It returns a lazy, immutable sequence, not
a list. *Follow-up:* the size of a `range` object does not grow with its length,
because values are computed from `start`, `stop` and `step` when needed.

### Q2. How do you loop from `n` down to 1?

`range(n, 0, -1)`. The stop is 0 because it is excluded. `range(n, 1, -1)` would end
at 2, a classic off-by-one error.

### Q3. What is the difference between `/` and `//`?

`/` is true division and returns `3.5` for `7 / 2`. `//` is floor division and
returns `3`. Floor means towards minus infinity, so `-7 // 2` is `-4`, while
`int(-7 / 2)` truncates to `-3`.

### Q4. What does `%` return when an operand is negative?

The remainder takes the sign of the divisor: `-7 % 2` is `1` and `7 % -2` is `-1`.
Java's `%` takes the sign of the dividend, so `-7 % 2` is `-1` there.

### Q5. What is the difference between `**` and `^`?

`**` raises to a power: `2 ** 3` is 8. `^` is bitwise exclusive OR: `2 ^ 3` is 1.

### Q6. What do `split()` and `join()` return?

`split()` returns a list of strings. `separator.join(strings)` returns one string
with the separator between items, and raises `TypeError` if an item is not a string.

### Q7. How does `split()` differ from `split(" ")`?

Without an argument, runs of any whitespace count as one separator and leading or
trailing whitespace produces no empty strings. With `" "`, every single space splits:
`"a  b".split(" ")` is `['a', '', 'b']`.

### Q8. What does it mean that strings are immutable?

No operation changes an existing string; "modifying" one builds a new object. This
makes strings safe to share and usable as dictionary keys. *Example:* after
`upper = name.upper()`, `name` is unchanged.

### Q9. How does slicing work?

`s[start:stop:step]` selects from `start` up to but excluding `stop`. Missing values
mean the ends, negative indexes count from the end, and out-of-range bounds are
clipped without an error. `s[::-1]` is a reversed copy.

### Q10. What does `enumerate()` do?

It yields `(index, item)` pairs while iterating, starting at 0 or at the `start`
argument. It replaces a manually updated counter.

### Q11. Why keep `input()` and `print()` out of the algorithm function?

A function that takes arguments and returns a value can be tested, reused and
composed. `main()` handles the console. The `if __name__ == "__main__":` guard runs
`main()` only when the file is executed, not when it is imported.

### Q12. How do permutations differ from combinations?

Order matters in a permutation and not in a combination. Four values have 24
permutations of all four, but only one combination of all four.

## Intermediate

### Q13. Is every nested loop O(n²)?

No. Multiply how often each level actually runs. A triangle's inner loop averages
about `n/2` passes, still O(n²). An inner loop with a fixed count, such as 10, leaves
the whole O(n). The four loops of the permutation exercise each run over four fixed
values, so the work is bounded.

### Q14. Why can repeated string concatenation be slow?

Each `result + piece` may copy the whole string built so far, giving O(n²) total
copying. Appending to a list and calling `"".join()` once is O(n). See also
[Q34](#q34-does-cpython-optimize--on-strings).

### Q15. Is slicing O(1)?

No. Slicing a string or list copies the selected items: O(k) time and space for `k`
items. A full-half comparison such as `s[:h] == s[h:]` therefore uses O(n) extra
space, while comparing by index uses O(1).

### Q16. Why is `0.1 + 0.2 == 0.3` false?

Floats are binary (IEEE 754 double precision on common platforms), which cannot
store 0.1 or 0.2 exactly. Compare with `math.isclose()`. For exact decimal
arithmetic, use the `decimal` module; for exact ratios, `fractions`.

### Q17. How do you reject invalid floating-point input?

`math.isfinite(x)` is `False` for infinity and NaN. An explicit check is needed
because every ordering comparison with NaN is `False`, so `x <= 0` lets NaN through.

### Q18. How do Python integers differ from Java's `int`?

Java's `int` is a fixed 32-bit value that silently wraps on overflow. Python's `int`
has arbitrary precision: it grows as needed and is limited by memory. Arithmetic on
large values therefore costs more than constant time.

### Q19. How do you count frequencies with a dictionary?

`counts[item] = counts.get(item, 0) + 1` for each item: O(n) on average.
`collections.Counter(items)` does the same and adds helpers such as `most_common()`.

### Q20. Why use a set for duplicate detection?

Membership is O(1) on average, against O(n) for a list. Elements must be hashable:
strings and tuples of hashable values work, lists do not.

### Q21. What is the worst-case cost of a set or dictionary lookup?

O(n), when many keys collide in the hash table. With ordinary keys and a good hash,
the average is O(1). State which one you mean.

### Q22. Do dictionaries and sets preserve insertion order?

Dictionaries do, as a language guarantee since Python 3.7. Sets make no ordering
promise. So `"".join(set(text))` cannot implement order-preserving deduplication.

### Q23. How do you remove duplicates while keeping order?

Keep a set of seen items and a list of kept ones, or use `dict.fromkeys(items)`,
whose keys are unique and ordered. Both are O(n) on average.

### Q24. Why does sorting not move lower-case letters first while keeping order?

`sorted("PyNaTive")` orders by code point, which puts upper case first and reorders
letters alphabetically. `sorted(text, key=str.isupper)` would work, because Python's
sort is stable, but it costs O(n log n) where one pass is enough.

### Q25. How do `isdecimal()`, `isdigit()` and `isnumeric()` differ?

They accept increasingly wide sets: decimal characters, then digit characters such
as `²`, then numeric ones such as `½`. Only decimal characters are safe to pass to
`int()`. See the [table in the notes](NOTES.md#character-classification-and-unicode).

### Q26. How does a symmetrical string differ from a palindrome?

Here, symmetrical means the two halves are equal (`abab`). A palindrome reads the
same backwards (`abba`). Some strings, such as `aaaa`, are both.

## Advanced and internals

### Q27. Why does Euclid's algorithm work, and how fast is it?

Any common divisor of `a` and `b` also divides `a % b`, and the reverse, so the GCD
does not change when the pair becomes `(b, a % b)`. The values at least halve every
two steps, giving O(log min(a, b)) steps, assuming constant-cost division.

### Q28. What is the difference between output space and auxiliary space?

Output space holds the result; auxiliary space is the extra memory used to compute
it. Building `n` pattern rows needs O(n²) output space but only O(n) auxiliary space
for the current row. State which you are counting.

### Q29. When is an "O(1)" claim misleading?

When its assumption does not hold. Set lookup is O(1) on average, not in the worst
case. `list.append` is amortized O(1): an occasional append resizes the list.
Integer addition is O(1) only for bounded sizes. Hashing a string of length `k`
costs O(k) the first time.

### Q30. What does a `for` loop do under the hood?

It calls `iter()` on the object and then `next()` repeatedly until `StopIteration`
is raised. That is why the same syntax works for ranges, strings, lists, dictionaries
and generators.

### Q31. Is the loop variable's range re-evaluated on every pass?

No. The expression after `in` is evaluated once, when the loop starts. Reassigning
the loop variable inside the body does not change which value comes next. A nested
loop's range is evaluated again each time that inner loop begins.

### Q32. What does `len()` count for a string?

Code points, not user-perceived characters. `é` can be one code point or `e` plus a
combining accent, and the two forms are unequal unless normalized with
`unicodedata.normalize()`. This matters when removing duplicate characters.

### Q33. Why can the iteration order of a set of strings differ between runs?

**CPython** randomizes string hashes per process by default (controlled by
`PYTHONHASHSEED`), so the layout of a set of strings can change. Code must not
depend on it.

### Q34. Does CPython optimize `+=` on strings?

**CPython** can sometimes extend a string in place when nothing else references it.
This is not guaranteed by the language and may not apply, so use `"".join()` when
building from many pieces.

### Q35. Does passing a generator to `join()` save memory?

Not in **CPython**: `str.join` first turns a non-list, non-tuple iterable into a list
so it can size the result. A generator expression there is a matter of readability.

### Q36. Can a very large integer always be converted to text?

Not by default in **CPython** 3.12. Conversion between `int` and decimal strings is
limited to 4300 digits to prevent denial-of-service through very slow conversions.
The limit raises `ValueError` and can be changed with
`sys.set_int_max_str_digits()`. Power-of-two bases, such as `int(s, 2)`, are not
limited.

### Q37. How does the complexity of generating permutations scale?

There are `n!` permutations of length `n`, so producing all of them costs O(n·n!).
`itertools.permutations()` yields them one at a time. Trying all `n**n` candidates
and filtering, as nested loops do, wastes far more work as `n` grows.

### Q38. How do you test a function that reads input and prints?

Replace `input` with `unittest.mock.patch("builtins.input", return_value="5")` and
capture output with `contextlib.redirect_stdout()`. Better still, keep the logic in
a function that returns values, as in [Q11](#q11-why-keep-input-and-print-out-of-the-algorithm-function).
