# `str`: `matches` and `rmatches`

## `matches`

```rust
pub fn matches<P: Pattern>(&self, pat: P) -> Matches<'_, P>
```

`impl str`. Stable since 1.2.0.

Returns an iterator over the disjoint matches of a pattern within the
given string slice.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

### Iterator behavior

[When the iterator is a `DoubleEndedIterator`](../splitting/split.md#iterator-behavior).

If the pattern allows a reverse search but its results might differ
from a forward search, the [`rmatches`](#rmatches) method can be used.

### Examples

```rust
let v: Vec<&str> = "abcXXXabcYYYabc".matches("abc").collect();
assert_eq!(v, ["abc", "abc", "abc"]);

let v: Vec<&str> = "1abc2abc3".matches(char::is_numeric).collect();
assert_eq!(v, ["1", "2", "3"]);
```

## `rmatches`

```rust
pub fn rmatches<P: Pattern>(&self, pat: P) -> RMatches<'_, P>
where
    for<'a> P::Searcher<'a>: ReverseSearcher<'a>,
```

`impl str`. Stable since 1.2.0.

Returns an iterator over the disjoint matches of a pattern within this
string slice, yielded in reverse order.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

### Iterator behavior

[Pattern that supports a reverse search, and iterating from both ends](../splitting/rsplit.md#iterator-behavior).

For iterating from the front, the [`matches`](#matches) method can be used.

### Examples

```rust
let v: Vec<&str> = "abcXXXabcYYYabc".rmatches("abc").collect();
assert_eq!(v, ["abc", "abc", "abc"]);

let v: Vec<&str> = "1abc2abc3".rmatches(char::is_numeric).collect();
assert_eq!(v, ["3", "2", "1"]);
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L2043).
