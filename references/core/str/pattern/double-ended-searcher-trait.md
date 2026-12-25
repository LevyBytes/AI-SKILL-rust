# `std::str::pattern::DoubleEndedSearcher` trait

```rust
pub trait DoubleEndedSearcher<'a>: ReverseSearcher<'a>
```

`std::str::pattern::DoubleEndedSearcher`, also `core::str::pattern::DoubleEndedSearcher`. Nightly-only: `pattern`.

A marker trait to express that a [`ReverseSearcher`](reverse-searcher-trait.md)
can be used for a [`DoubleEndedIterator`](../../iter/double-ended-iterator-trait/double-ended-iterator-trait.md) implementation.

For this, the impl of [`Searcher`](searcher-trait.md) and [`ReverseSearcher`](reverse-searcher-trait.md) need
to follow these conditions:

- All results of `next()` need to be identical
  to the results of `next_back()` in reverse order.
- `next()` and `next_back()` need to behave as
  the two ends of a range of values, that is they
  can not "walk past each other".

## Examples

`char::Searcher` is a `DoubleEndedSearcher` because searching for a
[`char`](../../primitive-types/char-type/char-type.md) only requires looking at one at a time, which behaves the same
from both ends.

`(&str)::Searcher` is not a `DoubleEndedSearcher` because
the pattern `"aa"` in the haystack `"aaa"` matches as either
`"[aa]a"` or `"a[aa]"`, depending on which side it is searched.

Source: [`pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/pattern.rs#L362).
