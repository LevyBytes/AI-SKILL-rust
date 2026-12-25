# `str`: `split_terminator` and `rsplit_terminator`

## `split_terminator`

```rust
pub fn split_terminator<P: Pattern>(&self, pat: P) -> SplitTerminator<'_, P>
```

`impl str`. Stable since 1.0.0.

Returns an iterator over substrings of the given string slice, separated
by characters matched by a pattern.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

Equivalent to [`split`](split.md), except that the trailing substring
is skipped if empty.

This method can be used for string data that is _terminated_,
rather than _separated_ by a pattern.

### Iterator behavior

[When the iterator is a `DoubleEndedIterator`](split.md#iterator-behavior).

If the pattern allows a reverse search but its results might differ
from a forward search, the [`rsplit_terminator`](#rsplit_terminator) method can be used.

### Examples

```rust
let v: Vec<&str> = "A.B.".split_terminator('.').collect();
assert_eq!(v, ["A", "B"]);

let v: Vec<&str> = "A..B..".split_terminator(".").collect();
assert_eq!(v, ["A", "", "B", ""]);

let v: Vec<&str> = "A.B:C.D".split_terminator(&['.', ':'][..]).collect();
assert_eq!(v, ["A", "B", "C", "D"]);
```

## `rsplit_terminator`

```rust
pub fn rsplit_terminator<P: Pattern>(&self, pat: P) -> RSplitTerminator<'_, P>
where
    for<'a> P::Searcher<'a>: ReverseSearcher<'a>,
```

`impl str`. Stable since 1.0.0.

Returns an iterator over substrings of `self`, separated by characters
matched by a pattern and yielded in reverse order.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

Equivalent to [`split`](split.md), except that the trailing substring is
skipped if empty.

This method can be used for string data that is _terminated_,
rather than _separated_ by a pattern.

### Iterator behavior

The returned iterator requires that the pattern supports a
reverse search, and it will be double ended if a forward/reverse
search yields the same elements.

For iterating from the front, the [`split_terminator`](#split_terminator) method can be
used.

### Examples

```rust
let v: Vec<&str> = "A.B.".rsplit_terminator('.').collect();
assert_eq!(v, ["B", "A"]);

let v: Vec<&str> = "A..B..".rsplit_terminator(".").collect();
assert_eq!(v, ["", "B", "", "A"]);

let v: Vec<&str> = "A.B:C.D".rsplit_terminator(&['.', ':'][..]).collect();
assert_eq!(v, ["D", "C", "B", "A"]);
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L1814).
