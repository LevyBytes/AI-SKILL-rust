# `str`: `split`

```rust
pub fn split<P: Pattern>(&self, pat: P) -> Split<'_, P>
```

`impl str`. Stable since 1.0.0.

Returns an iterator over substrings of this string slice, separated by
characters matched by a pattern.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

If there are no matches the full string slice is returned as the only
item in the iterator.

## Iterator behavior

The returned iterator will be a [`DoubleEndedIterator`](../../../iter/double-ended-iterator-trait/double-ended-iterator-trait.md) if the pattern
allows a reverse search and forward/reverse search yields the same
elements. This is true for, e.g., [`char`](../../char-type/char-type.md), but not for `&str`.

If the pattern allows a reverse search but its results might differ
from a forward search, the [`rsplit`](rsplit.md) method can be used.

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L1669).
