# `str`: `match_indices` and `rmatch_indices`

## `match_indices`

```rust
pub fn match_indices<P: Pattern>(&self, pat: P) -> MatchIndices<'_, P>
```

`impl str`. Stable since 1.5.0.

Returns an iterator over the disjoint matches of a pattern within this string
slice as well as the index that the match starts at.

For matches of `pat` within `self` that overlap, only the indices
corresponding to the first match are returned.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

### Iterator behavior

[When the iterator is a `DoubleEndedIterator`](../splitting/split.md#iterator-behavior).

If the pattern allows a reverse search but its results might differ
from a forward search, the [`rmatch_indices`](#rmatch_indices) method can be used.

### Examples

```rust
let v: Vec<_> = "abcXXXabcYYYabc".match_indices("abc").collect();
assert_eq!(v, [(0, "abc"), (6, "abc"), (12, "abc")]);

let v: Vec<_> = "1abcabc2".match_indices("abc").collect();
assert_eq!(v, [(1, "abc"), (4, "abc")]);

let v: Vec<_> = "ababa".match_indices("aba").collect();
assert_eq!(v, [(0, "aba")]); // only the first `aba`
```

## `rmatch_indices`

```rust
pub fn rmatch_indices<P: Pattern>(&self, pat: P) -> RMatchIndices<'_, P>
where
    for<'a> P::Searcher<'a>: ReverseSearcher<'a>,
```

`impl str`. Stable since 1.5.0.

Returns an iterator over the disjoint matches of a pattern within `self`,
yielded in reverse order along with the index of the match.

For matches of `pat` within `self` that overlap, only the indices
corresponding to the last match are returned.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

### Iterator behavior

[Pattern that supports a reverse search, and iterating from both ends](../splitting/rsplit.md#iterator-behavior).

For iterating from the front, the [`match_indices`](#match_indices) method can be used.

### Examples

```rust
let v: Vec<_> = "abcXXXabcYYYabc".rmatch_indices("abc").collect();
assert_eq!(v, [(12, "abc"), (6, "abc"), (0, "abc")]);

let v: Vec<_> = "1abcabc2".rmatch_indices("abc").collect();
assert_eq!(v, [(4, "abc"), (1, "abc")]);

let v: Vec<_> = "ababa".rmatch_indices("aba").collect();
assert_eq!(v, [(2, "aba")]); // only the last `aba`
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L2121).
